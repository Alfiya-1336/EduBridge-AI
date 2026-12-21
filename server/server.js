const express = require("express");
const path = require("path");
const { spawn } = require("child_process");

require("dotenv").config({
    path: path.join(__dirname, "../.env")
});

const { GoogleGenAI } = require("@google/genai");

const app = express();
const PORT = process.env.PORT || 3002;

app.use(express.json({ limit: "1mb" }));
app.use(express.static(path.join(__dirname, "../public")));

const ai = process.env.GEMINI_API_KEY
    ? new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY })
    : null;

// ==========================================
// PYTHON MODULE INTEGRATION
// ==========================================

function runPython(action, data) {
    return new Promise((resolve, reject) => {
        const python = spawn(
            process.env.PYTHON_COMMAND ||
            (process.platform === "win32" ? "py" : "python3"),
            ["bridge.py"],
            {
                cwd: path.join(__dirname, ".."),
                env: {
                    ...process.env,
                    PYTHONIOENCODING: "utf-8"
                }
            }
        );

        let output = "";
        let error = "";

        const timer = setTimeout(() => {
            python.kill();
            reject(new Error("Python request timed out"));
        }, action === "study_plan" ? 90000 : 60000);

        python.stdout.setEncoding("utf8");
        python.stderr.setEncoding("utf8");

        python.stdout.on("data", chunk => {
            output += chunk;
        });

        python.stderr.on("data", chunk => {
            error += chunk;
        });

        python.on("error", err => {
            clearTimeout(timer);
            reject(err);
        });

        python.stdin.on("error", err => {
            clearTimeout(timer);
            reject(err);
        });

        python.on("close", code => {
            clearTimeout(timer);

            if (code !== 0) {
                return reject(new Error(error || "Python failed"));
            }

            try {
                resolve(JSON.parse(output));
            } catch {
                reject(new Error("Invalid Python response"));
            }
        });

        python.stdin.end(JSON.stringify({ action, data }));
    });
}

// ==========================================
// BACKEND HEALTH CHECK
// ==========================================

app.get("/api/health", (req, res) => {
    res.json({
        success: true,
        message: "EduBridge AI backend is running!",
        geminiConfigured: Boolean(ai)
    });
});

// ==========================================
// MEMBER 3 - SCHOLARSHIP MATCHER
// ==========================================

app.post("/api/scholarships", async (req, res) => {
    try {
        const result = await runPython(
            "scholarships", req.body
        );

        res.json({
            success: true,
            ...result
        });

    } catch (error) {
        console.error("Scholarship Error:", error);

        res.status(500).json({
            success: false,
            message: "Scholarship matching failed."
        });
    }
});

// ==========================================
// MEMBER 4 - MULTILINGUAL CHECKLIST
// ==========================================

app.post("/api/checklist", async (req, res) => {
    try {
        const result = await runPython(
            "checklist", req.body
        );

        res.json({
            success: true,
            checklist: result
        });

    } catch (error) {
        console.error("Checklist Error:", error);

        res.status(500).json({
            success: false,
            message: "Checklist generation failed."
        });
    }
});

// ==========================================
// MEMBER 4 - CHATBOT FALLBACK
// ==========================================

app.post("/api/fallback", async (req, res) => {
    try {
        const result = await runPython(
            "fallback", req.body
        );

        res.json({
            success: true,
            reply: result
        });

    } catch (error) {
        console.error("Fallback Error:", error);

        res.status(500).json({
            success: false,
            message: "Assistant unavailable."
        });
    }
});

// ==========================================
// AI NOTICE SIMPLIFIER
// ==========================================

app.post("/api/simplify-notice", async (req, res) => {
    try {
        const { notice, language } = req.body;

        if (typeof notice !== "string" || !notice.trim()) {
            return res.status(400).json({
                success: false,
                message: "Please provide a notice."
            });
        }

        if (!["English", "Hindi", "Marathi"].includes(language)) {
            return res.status(400).json({
                success: false,
                message: "Please select a supported language."
            });
        }

        if (!ai) {
            return res.status(500).json({
                success: false,
                message: "Gemini API key is missing. Check your .env file."
            });
        }

        const response = await ai.models.generateContent({
            model: "gemini-3.5-flash-lite",
            contents: `
You are EduBridge AI, an educational notice assistant.

Explain this college or school notice in simple ${language}.

Include:
1. Main announcement
2. Important dates and deadlines
3. Eligibility
4. Required documents
5. What students should do next

Use only information present in the notice.
Never invent dates, fees, eligibility rules or documents.
Clearly mention when information is not provided.

Notice:
${notice.trim()}
`
        });

        res.json({
            success: true,
            summary: response.text
        });

    } catch (error) {
        console.error("Gemini Notice Simplifier Error:", error);

        res.status(500).json({
            success: false,
            message: "Unable to simplify the notice right now. Please try again."
        });
    }
});

// ==========================================
// EDUBRIDGE AI - STUDENT CHATBOT
// ==========================================

app.post("/api/chat", async (req, res) => {
    const { message, language = "English" } = req.body || {};

    if (typeof message !== "string" || !message.trim()) {
        return res.status(400).json({
            success: false,
            message: "Please enter a question."
        });
    }

    if (message.length > 3000) {
        return res.status(400).json({
            success: false,
            message: "Your question is too long. Please keep it under 3000 characters."
        });
    }

    const selectedLanguage =
        ["English", "Hindi", "Marathi"].includes(language)
            ? language
            : "English";

    try {
        if (ai) {
            const response = await ai.models.generateContent({
                model: "gemini-3.5-flash-lite",
                contents: `
You are EduBridge AI, a friendly educational assistant.

Respond in ${selectedLanguage}.

Help students with:
1. Scholarships and financial assistance
2. College admissions
3. Required educational documents
4. Admission procedures
5. Educational notices
6. Courses and career guidance

Instructions:
- Explain everything in simple, student-friendly language.
- Give clear, structured answers.
- Do not invent scholarship amounts, deadlines, eligibility rules or official requirements.
- Advise students to verify information through official websites.
- If you do not know something, say so honestly.

Student's question:
${message.trim()}
`
            });

            if (response.text && response.text.trim()) {
                return res.json({
                    success: true,
                    reply: response.text,
                    source: "gemini"
                });
            }
        }

    } catch (error) {
        console.error("Gemini Chatbot Error:", error);
    }

    // Automatic fallback when Gemini is unavailable

    try {
        const reply = await runPython("fallback", {
            message: message.trim(),
            language: selectedLanguage
        });

        res.json({
            success: true,
            reply: reply,
            source: "fallback"
        });

    } catch (error) {
        console.error("Chatbot Fallback Error:", error);

        res.status(500).json({
            success: false,
            message: "Unable to answer right now. Please try again."
        });
    }
});

// ==========================================
// START SERVER
// ==========================================
app.post("/api/study-plan", async (req, res) => {
    try {
        const {
            subject,
            topics,
            exam_date,
            hours_per_day,
            language
        } = req.body;

        if (!subject || !topics || !exam_date ||
            !Number.isFinite(Number(hours_per_day)) ||
            Number(hours_per_day) <= 0 ||
            Number(hours_per_day) > 24) {
            return res.status(400).json({
                success: false,
                message: "Please enter valid study details."
            });
        }

        const plan = await runPython("study_plan", {
            subject,
            topics,
            exam_date,
            hours_per_day: Number(hours_per_day),
            language: language || "English"
        });

        res.json({
            success: true,
            plan
        });

    } catch (error) {
        console.error("Study Planner Error:", error);

        res.status(500).json({
            success: false,
            message: "Unable to generate study plan."
        });
    }
});

app.listen(PORT, "0.0.0.0", () => {
    console.log("================================");
    console.log("          EDUBRIDGE AI");
    console.log("================================");
    console.log(`Server running on port ${PORT}`);

    if (ai) {
        console.log("Gemini API key configured!");
    } else {
        console.log("Gemini key missing - chatbot fallback enabled.");
    }

    console.log("Python integration routes registered!");
});
