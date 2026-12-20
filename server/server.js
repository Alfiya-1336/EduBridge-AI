
const express = require("express");
const path = require("path");

require("dotenv").config({
    path: path.join(__dirname, "../.env")
});

const { GoogleGenAI } = require("@google/genai");

const app = express();
const PORT = 3000;

app.use(express.json({ limit: "1mb" }));
app.use(express.static(path.join(__dirname, "../public")));

const ai = process.env.GEMINI_API_KEY
    ? new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY })
    : null;

// Backend health check
app.get("/api/health", (req, res) => {
    res.json({
        success: true,
        message: "EduBridge AI Gemini backend is connected!"
    });
});

// AI Notice Simplifier
app.post("/api/simplify-notice", async (req, res) => {
    try {
        const { notice, language } = req.body;

        if (!notice || !notice.trim()) {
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
// EDUBRIDGE AI - STUDENT CHATBOT API
// ==========================================

app.post("/api/chat", async (req, res) => {
    try {
        const { message } = req.body;

        if (!message || typeof message !== "string" || !message.trim()) {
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

        if (!ai) {
            return res.status(500).json({
                success: false,
                message: "Gemini API key is missing. Check your .env file."
            });
        }

        const response = await ai.models.generateContent({
            model: "gemini-3.5-flash-lite",
            contents: `
You are EduBridge AI, a friendly educational assistant.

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
- If information may have changed, advise students to verify it through the official website.
- If you do not know something, say so honestly.

Student's question:
${message.trim()}
`
        });

        res.json({
            success: true,
            reply: response.text
        });

    } catch (error) {
        console.error("Gemini Chatbot Error:", error);

        res.status(500).json({
            success: false,
            message: "Unable to answer right now. Please try again."
        });
    }
});

// Start server
app.listen(PORT, () => {
    console.log("================================");
    console.log("          EDUBRIDGE AI");
    console.log("================================");
    console.log(`Server running at http://localhost:${PORT}`);
    console.log("Gemini backend is ready!");
});
