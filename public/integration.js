document.addEventListener("DOMContentLoaded", () => {

    async function callAPI(endpoint, data) {
        const response = await fetch(endpoint, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.message || "Request failed");
        }

        return result;
    }

    // Styling
    const style = document.createElement("style");

    style.textContent = `
        .eb-panel {
            max-width: 1100px;
            margin: 30px auto;
            padding: 25px;
            background: white;
            color: #1e293b;
            border-radius: 16px;
            box-shadow: 0 4px 20px #00000012;
            text-align: left;
        }

        .eb-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 16px;
            margin: 20px 0;
        }

        .eb-panel label {
            display: block;
            font-weight: 600;
        }

        .eb-panel input:not([type="checkbox"]),
        .eb-panel select {
            width: 100%;
            box-sizing: border-box;
            padding: 12px;
            margin-top: 6px;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            background: white;
            color: #1e293b;
        }

        .eb-button {
            background: #2563eb;
            color: white;
            border: none;
            padding: 13px 24px;
            border-radius: 8px;
            cursor: pointer;
            margin: 10px 0;
        }

        .eb-button:disabled {
            opacity: 0.6;
        }

        .eb-result {
            padding: 18px;
            border: 1px solid #dbeafe;
            border-radius: 12px;
            margin: 15px 0;
            background: #f8fafc;
        }

        .eb-result p {
            margin: 8px 0;
        }

        .eb-task {
            padding: 12px;
            margin: 8px 0;
            background: #f1f5f9;
            border-radius: 8px;
        }

        .eb-panel progress {
            width: 100%;
            height: 20px;
        }
    `;

    document.head.appendChild(style);

    // =====================================
    // MEMBER 3 - SMART SCHOLARSHIP FINDER
    // =====================================

    const scholarshipSection =
        document.getElementById("scholarship-finder");

    if (scholarshipSection) {

        // Hide old demo listings
        scholarshipSection.querySelectorAll(
            ".scholarship-search, #scholarshipContainer, #noScholarships, .demo-notice"
        ).forEach(element => {
            element.style.setProperty(
                "display", "none", "important"
            );
        });

        const panel = document.createElement("div");
        panel.className = "eb-panel";

        panel.innerHTML = `
            <h2>Smart Scholarship Matching</h2>
            <p>Enter your details to discover potential scholarships.</p>

            <form id="ebScholarshipForm">
                <div class="eb-grid">

                    <label>Course
                        <input name="course" placeholder="B.Sc. IT">
                    </label>

                    <label>Education Level
                        <select name="education_level">
                            <option value="">Select level</option>
                            <option>Higher Education</option>
                            <option>Post Matric</option>
                            <option>School</option>
                        </select>
                    </label>

                    <label>Domicile State
                        <input name="state" placeholder="Maharashtra">
                    </label>

                    <label>Category
                        <select name="category">
                            <option value="">Select category</option>
                            <option>General</option>
                            <option>OBC</option>
                            <option>SC</option>
                            <option>ST</option>
                            <option>Neo Buddhist</option>
                            <option>EWS</option>
                            <option>Other</option>
                        </select>
                    </label>

                    <label>Gender
                        <select name="gender">
                            <option value="">Select gender</option>
                            <option>Female</option>
                            <option>Male</option>
                            <option>Other</option>
                        </select>
                    </label>

                    <label>Annual Family Income (INR)
                        <input name="income" type="number"
                            min="0" placeholder="180000">
                    </label>

                    <label>Percentage
                        <input name="percentage" type="number"
                            min="0" max="100" step="0.01"
                            placeholder="82">
                    </label>

                    <label>Current Year
                        <input name="year" type="number"
                            min="1" placeholder="2">
                    </label>

                </div>

                <button class="eb-button" type="submit">
                    Find My Scholarships
                </button>
            </form>

            <p>Current dataset covers selected Maharashtra schemes.
            Always verify final eligibility on the official portal.</p>

            <div id="ebScholarshipResults"
                aria-live="polite"></div>
        `;

        scholarshipSection.appendChild(panel);

        const form = document.getElementById(
            "ebScholarshipForm"
        );

        const output = document.getElementById(
            "ebScholarshipResults"
        );

        form.addEventListener("submit", async event => {
            event.preventDefault();

            const button = form.querySelector("button");
            button.disabled = true;

            const data = Object.fromEntries(
                new FormData(form)
            );

            ["income", "percentage", "year"].forEach(key => {
                data[key] = data[key] === ""
                    ? null
                    : Number(data[key]);
            });

            output.textContent = "Finding scholarships...";

            try {
                const result = await callAPI(
                    "/api/scholarships", data
                );

                output.replaceChildren();

                const summary = document.createElement("h3");

                summary.textContent =
                    `${result.matched.length} matches | ` +
                    `${result.needs_verification.length} potential matches | ` +
                    `${result.not_matched.length} not matched | ` +
                    `${result.missing_information.length} incomplete`;

                output.appendChild(summary);

                const scholarships = [
                    ...result.matched,
                    ...result.needs_verification,
                    ...result.missing_information,
                    ...result.not_matched
                ];

                scholarships.forEach(item => {

                    const card = document.createElement("div");
                    card.className = "eb-result";

                    const heading = document.createElement("h3");
                    heading.textContent = item.name;
                    card.appendChild(heading);

                    function addLine(label, value) {
                        if (!value || !value.length) return;

                        const p = document.createElement("p");

                        p.textContent = label + ": " +
                            (Array.isArray(value)
                                ? value.join(", ")
                                : value);

                        card.appendChild(p);
                    }

                    addLine("Status", item.status);
                    addLine("Provider", item.provider);
                    addLine("Benefit", item.benefit);
                    addLine("Matching reasons", item.reasons);
                    addLine("Not eligible because", item.failed);
                    addLine("Missing information", item.missing);
                    addLine("Documents", item.documents);
                    addLine("Verify", item.verification);

                    if (item.official_url &&
                        item.official_url.startsWith("https://")) {

                        const link = document.createElement("a");

                        link.href = item.official_url;
                        link.target = "_blank";
                        link.rel = "noopener noreferrer";
                        link.textContent = "Visit Official Portal";

                        card.appendChild(link);
                    }

                    output.appendChild(card);
                });

            } catch (error) {
                output.textContent = error.message;
            } finally {
                button.disabled = false;
            }
        });
    }

    // =====================================
    // MEMBER 4 - MULTILINGUAL CHECKLIST
    // =====================================

    const admissionSection =
        document.getElementById("admissions");

    if (admissionSection) {

        const panel = document.createElement("div");

        panel.className = "eb-panel";
        panel.id = "documents";

        panel.innerHTML = `
            <h2>Multilingual Student Checklist</h2>

            <p>Generate a checklist in your preferred language.</p>

            <form id="ebChecklistForm">

                <div class="eb-grid">

                    <label>Select Topic
                        <select name="topic">
                            <option>Scholarship Application</option>
                            <option>Admission Process</option>
                            <option>Document Verification</option>
                        </select>
                    </label>

                    <label>Select Language
                        <select name="language">
                            <option>English</option>
                            <option>Hindi</option>
                            <option>Marathi</option>
                        </select>
                    </label>

                </div>

                <button type="submit" class="eb-button">
                    Generate Checklist
                </button>

            </form>

            <h3>Task Progress</h3>

            <progress id="ebProgress"
                value="0" max="100"></progress>

            <p id="ebProgressText">0% completed</p>

            <div id="ebChecklistResults"
                aria-live="polite"></div>

            <p>These are general preparation steps.
            Verify official requirements separately.</p>
        `;

        admissionSection.appendChild(panel);

        const form = document.getElementById(
            "ebChecklistForm"
        );

        const output = document.getElementById(
            "ebChecklistResults"
        );

        function updateProgress() {
            const total = output.querySelectorAll(
                'input[type="checkbox"]'
            ).length;

            const completed = output.querySelectorAll(
                'input[type="checkbox"]:checked'
            ).length;

            const percentage = total
                ? Math.round(completed / total * 100)
                : 0;

            document.getElementById("ebProgress").value =
                percentage;

            document.getElementById("ebProgressText").textContent =
                `${completed}/${total} tasks completed (${percentage}%)`;
        }

        form.addEventListener("submit", async event => {
            event.preventDefault();

            const button = form.querySelector("button");
            button.disabled = true;

            output.textContent = "Generating checklist...";
            updateProgress();

            try {
                const data = Object.fromEntries(
                    new FormData(form)
                );

                const result = await callAPI(
                    "/api/checklist", data
                );

                output.replaceChildren();

                result.checklist.split("\n")
                    .filter(line => line.trim())
                    .forEach(task => {

                        const label =
                            document.createElement("label");

                        label.className = "eb-task";

                        const checkbox =
                            document.createElement("input");

                        checkbox.type = "checkbox";

                        checkbox.addEventListener(
                            "change", updateProgress
                        );

                        label.appendChild(checkbox);

                        label.appendChild(
                            document.createTextNode(" " + task)
                        );

                        output.appendChild(label);
                    });

                updateProgress();

            } catch (error) {
                output.textContent = error.message;
            } finally {
                button.disabled = false;
            }
        });
    }

    // Fix existing navigation links

    document.querySelectorAll('a[href="#scholarships"]')
        .forEach(link => {
            link.href = "#scholarship-finder";
        });

    document.querySelectorAll('a[href="#admission"]')
        .forEach(link => {
            link.href = "#admissions";
        });

    const scholarshipLink =
        document.querySelector("#scholarships a");

    if (scholarshipLink) {
        scholarshipLink.href = "#scholarship-finder";
    }
});
document.addEventListener("DOMContentLoaded", () => {

    const dashboard = document.getElementById("student-dashboard");

    if (!dashboard) return;

    // =====================================
    // AI STUDY PLANNER
    // =====================================

    const planner = document.createElement("section");

    planner.className = "eb-panel";
    planner.id = "study-planner";

    planner.innerHTML = `
        <h2>AI Study Planner</h2>

        <p>Create your personalized exam preparation plan.</p>

        <form id="ebStudyForm">

            <div class="eb-grid">

                <label>Subject
                    <input name="subject"
                        placeholder="Example: Python"
                        required>
                </label>

                <label>Topics / Syllabus
                    <input name="topics"
                        placeholder="Loops, Functions, Lists"
                        required>
                </label>

                <label>Exam Date
                    <input type="date"
                        name="exam_date"
                        required>
                </label>

                <label>Daily Study Hours
                    <input type="number"
                        name="hours_per_day"
                        min="0.5"
                        max="24"
                        step="0.5"
                        value="2"
                        required>
                </label>

                <label>Language
                    <select name="language">
                        <option>English</option>
                        <option>Hindi</option>
                        <option>Marathi</option>
                    </select>
                </label>

            </div>

            <button class="eb-button" type="submit">
                Generate Study Plan
            </button>

        </form>

        <div id="ebStudyResult"
            class="eb-result"
            style="white-space:pre-wrap; overflow-wrap:anywhere; line-height:1.8;"
            aria-live="polite">
            Your study plan will appear here.
        </div>

        <button id="ebDownloadPlan"
            class="eb-button"
            type="button"
            hidden>
            Download Study Plan
        </button>
    `;

    dashboard.appendChild(planner);

    const studyForm = document.getElementById("ebStudyForm");
    const studyResult = document.getElementById("ebStudyResult");
    const downloadButton = document.getElementById("ebDownloadPlan");

    const tomorrow = new Date();

    tomorrow.setDate(tomorrow.getDate() + 1);

    studyForm.elements.exam_date.min =
        tomorrow.getFullYear() + "-" +
        String(tomorrow.getMonth() + 1).padStart(2, "0") + "-" +
        String(tomorrow.getDate()).padStart(2, "0");

    studyForm.addEventListener("submit", async event => {

        event.preventDefault();

        const button = studyForm.querySelector("button");

        const data = Object.fromEntries(
            new FormData(studyForm)
        );

        button.disabled = true;
        downloadButton.hidden = true;

        studyResult.textContent =
            "Generating your personalized study plan...";

        try {

            const response = await fetch("/api/study-plan", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (!response.ok || !result.success) {
                throw new Error(
                    result.message || "Unable to generate plan."
                );
            }

            if (!result.plan) {
                throw new Error("No study plan received.");
            }

            studyResult.textContent = result.plan
                .replace(/\*\*/g, "")
                .replace(/^#{1,6}\s*/gm, "");

            downloadButton.hidden = false;

        } catch (error) {

            studyResult.textContent =
                "Error: " + error.message;

        } finally {

            button.disabled = false;

        }

    });

    // Download Study Plan

    downloadButton.addEventListener("click", () => {

        const blob = new Blob(
            [studyResult.textContent],
            { type: "text/plain;charset=utf-8" }
        );

        const url = URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;
        link.download = "EduBridge-Study-Plan.txt";

        document.body.appendChild(link);

        link.click();
        link.remove();

        setTimeout(() => URL.revokeObjectURL(url), 1000);

    });


    // =====================================
    // STUDENT PROGRESS ANALYTICS
    // =====================================

    const days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ];

    const analytics = document.createElement("section");

    analytics.className = "eb-panel";
    analytics.id = "progress-analytics";

    analytics.innerHTML = `
        <h2>Student Progress Analytics</h2>

        <p>Track your study hours and checklist completion.</p>

        <div class="eb-grid">

            <div class="eb-result">
                <h3 id="ebTotalHours">0 hrs</h3>
                <p>Total Study Hours</p>
            </div>

            <div class="eb-result">
                <h3 id="ebCompletedTasks">0</h3>
                <p>Completed Tasks</p>
            </div>

            <div class="eb-result">
                <h3 id="ebPendingTasks">0</h3>
                <p>Pending Tasks</p>
            </div>

            <div class="eb-result">
                <h3 id="ebCompletionRate">0%</h3>
                <p>Task Completion</p>
            </div>

        </div>

        <h3>Weekly Study Hours</h3>

        <form id="ebHoursForm">

            <div class="eb-grid">

                ${days.map((day, index) => `
                    <label>${day}
                        <input type="number"
                            id="ebHours${index}"
                            min="0"
                            max="24"
                            step="0.5"
                            value="0"
                            required>
                    </label>
                `).join("")}

            </div>

            <button class="eb-button" type="submit">
                Save Study Hours
            </button>

        </form>

        <p id="ebAnalyticsMessage"
            aria-live="polite"></p>

        <h3>Weekly Study Chart</h3>

        <div id="ebWeeklyChart"></div>

        <h3>Overall Checklist Progress</h3>

        <progress id="ebOverallProgress"
            value="0"
            max="100"></progress>

        <p id="ebProgressMessage">
            Generate a checklist to track your progress.
        </p>
    `;

    dashboard.appendChild(analytics);


    // =====================================
    // LOAD SAVED STUDY HOURS
    // =====================================

    let weeklyHours = Array(7).fill(0);

    try {

        const saved = JSON.parse(
            localStorage.getItem("edubridgeWeeklyHours")
            || "null"
        );

        if (Array.isArray(saved) && saved.length === 7) {

            weeklyHours = saved.map(value => {

                const number = Number(value);

                return Number.isFinite(number)
                    ? Math.max(0, Math.min(24, number))
                    : 0;

            });

        }

    } catch (error) {

        console.warn("Unable to load saved study hours.");

    }

    weeklyHours.forEach((hours, index) => {

        document.getElementById(
            "ebHours" + index
        ).value = hours;

    });


    // =====================================
    // UPDATE ANALYTICS
    // =====================================

    function updateAnalytics() {

        const totalHours = weeklyHours.reduce(
            (sum, hours) => sum + hours, 0
        );

        const tasks = document.querySelectorAll(
            '#ebChecklistResults input[type="checkbox"]'
        );

        const completed = Array.from(tasks).filter(
            task => task.checked
        ).length;

        const pending = tasks.length - completed;

        const percentage = tasks.length
            ? Math.round(completed / tasks.length * 100)
            : 0;

        document.getElementById(
            "ebTotalHours"
        ).textContent = totalHours + " hrs";

        document.getElementById(
            "ebCompletedTasks"
        ).textContent = completed;

        document.getElementById(
            "ebPendingTasks"
        ).textContent = pending;

        document.getElementById(
            "ebCompletionRate"
        ).textContent = percentage + "%";

        document.getElementById(
            "ebOverallProgress"
        ).value = percentage;

        document.getElementById(
            "ebProgressMessage"
        ).textContent = tasks.length === 0
            ? "Generate a checklist to track your progress."
            : percentage === 100
                ? "Congratulations! All tasks completed!"
                : completed + "/" + tasks.length +
                  " tasks completed (" + percentage + "%)";

        const maxHours = Math.max(1, ...weeklyHours);

        document.getElementById("ebWeeklyChart").innerHTML =
            days.map((day, index) => `

                <div style="margin:15px 0;">

                    <div style="display:flex;
                        justify-content:space-between;
                        margin-bottom:6px;">

                        <strong>${day}</strong>

                        <span>${weeklyHours[index]} hrs</span>

                    </div>

                    <div style="background:#e2e8f0;
                        height:20px;
                        border-radius:8px;
                        overflow:hidden;">

                        <div style="
                            background:#2563eb;
                            height:100%;
                            border-radius:8px;
                            width:${
                                weeklyHours[index] /
                                maxHours * 100
                            }%;">
                        </div>

                    </div>

                </div>

            `).join("");

    }


    // =====================================
    // SAVE STUDY HOURS
    // =====================================

    document.getElementById(
        "ebHoursForm"
    ).addEventListener("submit", event => {

        event.preventDefault();

        weeklyHours = days.map((day, index) => {

            return Number(
                document.getElementById(
                    "ebHours" + index
                ).value
            ) || 0;

        });

        try {

            localStorage.setItem(
                "edubridgeWeeklyHours",
                JSON.stringify(weeklyHours)
            );

            document.getElementById(
                "ebAnalyticsMessage"
            ).textContent = "Study hours saved successfully!";

        } catch (error) {

            document.getElementById(
                "ebAnalyticsMessage"
            ).textContent =
                "Hours updated, but browser storage is unavailable.";

        }

        updateAnalytics();

    });


    // =====================================
    // AUTOMATIC CHECKLIST TRACKING
    // =====================================

    document.addEventListener("change", event => {

        if (event.target.matches(
            '#ebChecklistResults input[type="checkbox"]'
        )) {

            updateAnalytics();

        }

    });

    const checklistResults =
        document.getElementById("ebChecklistResults");

    if (checklistResults) {

        const observer = new MutationObserver(
            updateAnalytics
        );

        observer.observe(checklistResults, {
            childList: true,
            subtree: true
        });

    }

    updateAnalytics();

});