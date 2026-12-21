
// =====================================
// EDUBRIDGE AI - JAVASCRIPT
// =====================================


// 1. WELCOME MESSAGE

document.addEventListener("DOMContentLoaded", () => {

    console.log("EduBridge AI website loaded successfully!");

    // Smooth navigation
    document.querySelectorAll('a[href^="#"]').forEach(link => {

        link.addEventListener("click", function (event) {

            const targetId = this.getAttribute("href");

            if (!targetId || targetId === "#") {
                event.preventDefault();
                return;
            }

            const target = document.querySelector(targetId);

            if (target) {
                event.preventDefault();

                target.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }

        });

    });


    // 2. SERVICE CARD INTERACTIONS

    const serviceLinks = document.querySelectorAll(".service-card a");

    serviceLinks.forEach(link => {

        link.addEventListener("click", function (event) {

            const title = this.closest(".service-card")
                .querySelector("h3").textContent;

            if (this.getAttribute("href") === "#") {
                event.preventDefault();

                alert(
                    title + " section is coming soon!\n\n" +
                    "We are working to bring this feature to EduBridge AI."
                );
            }

        });

    });


    // 3. AI ASSISTANT BUTTON

    const assistantButton = document.querySelector(
        ".assistant .primary-button"
    );

    if (assistantButton) {

        assistantButton.addEventListener("click", function (event) {

            event.preventDefault();

            alert(
                "Welcome to EduBridge AI Assistant!\n\n" +
                "Our AI-powered student assistant is coming soon."
            );

        });

    }


    // 4. NAVBAR SCROLL EFFECT

    window.addEventListener("scroll", () => {

        const navbar = document.querySelector(".navbar");

        if (window.scrollY > 50) {
            navbar.style.boxShadow =
                "0 5px 20px rgba(0,0,0,0.10)";
        } else {
            navbar.style.boxShadow =
                "0 3px 15px rgba(0,0,0,0.05)";
        }

    });

});

// =====================================
// SCHOLARSHIP FINDER FUNCTIONALITY
// =====================================

document.addEventListener("DOMContentLoaded", () => {

    const searchInput = document.getElementById("scholarshipSearch");
    const educationFilter = document.getElementById("educationFilter");
    const searchButton = document.getElementById("searchScholarships");
    const scholarshipCards = document.querySelectorAll(".scholarship-card");
    const noResults = document.getElementById("noScholarships");

    // SEARCH AND FILTER FUNCTION

    function filterScholarships() {

        const searchValue = searchInput.value.toLowerCase().trim();
        const selectedLevel = educationFilter.value;

        let visibleCount = 0;

        scholarshipCards.forEach(card => {

            const scholarshipName = card.dataset.name.toLowerCase();
            const scholarshipLevel = card.dataset.level;

            const matchesSearch =
                scholarshipName.includes(searchValue);

            const matchesLevel =
                selectedLevel === "all" ||
                scholarshipLevel === selectedLevel;

            if (matchesSearch && matchesLevel) {

                card.style.display = "block";
                visibleCount++;

            } else {

                card.style.display = "none";

            }

        });

        noResults.hidden = visibleCount !== 0;

    }


    // SEARCH BUTTON

    searchButton.addEventListener("click", filterScholarships);


    // LIVE SEARCH

    searchInput.addEventListener("input", filterScholarships);


    // FILTER CHANGE

    educationFilter.addEventListener("change", filterScholarships);


    // SCHOLARSHIP DETAILS BUTTONS

    document.querySelectorAll(".scholarship-details").forEach(button => {

        button.addEventListener("click", function () {

            const card = this.closest(".scholarship-card");

            const name = card.querySelector("h3").textContent;
            const description = card.querySelector("p").textContent;
            const level = card.dataset.level;

            alert(
                "SCHOLARSHIP DETAILS\n\n" +
                "Name: " + name + "\n\n" +
                "Description: " + description + "\n\n" +
                "Education Level: " + level + "\n\n" +
                "This is a demonstration listing. " +
                "Verified eligibility and application information will be added later."
            );

        });

    });

});

// =====================================
// COLLEGE ADMISSION GUIDE FUNCTIONALITY
// =====================================

document.addEventListener("DOMContentLoaded", () => {

    const searchInput = document.getElementById("admissionSearch");
    const levelFilter = document.getElementById("admissionLevel");
    const admissionCards = document.querySelectorAll(".admission-card");

    // 1. SEARCH AND FILTER ADMISSION CARDS

    function filterAdmissions() {

        const searchValue = searchInput.value.toLowerCase().trim();
        const selectedLevel = levelFilter.value;

        admissionCards.forEach(card => {

            const cardText = card.textContent.toLowerCase();
            const cardLevel = card.dataset.level;

            const matchesSearch = cardText.includes(searchValue);

            const matchesLevel =
                selectedLevel === "all" ||
                cardLevel === selectedLevel ||
                cardLevel === "all";

            card.style.display =
                matchesSearch && matchesLevel ? "block" : "none";

        });

    }

    searchInput.addEventListener("input", filterAdmissions);
    levelFilter.addEventListener("change", filterAdmissions);


    // 2. ADMISSION DETAILS

    document.querySelectorAll(".admission-details").forEach(button => {

        button.addEventListener("click", function () {

            const card = this.closest(".admission-card");

            const title = card.querySelector("h3").textContent;
            const description = card.querySelector("p").textContent;

            const steps = Array.from(
                card.querySelectorAll("li")
            ).map((item, index) =>
                (index + 1) + ". " + item.textContent
            ).join("\n");

            alert(
                title.toUpperCase() +
                "\n\n" +
                description +
                "\n\nADMISSION STEPS:\n\n" +
                steps +
                "\n\nAlways verify the final procedure " +
                "with the official college website."
            );

        });

    });


    // 3. DOCUMENT CHECKLIST PROGRESS

    const checklist = document.querySelector(".document-checklist");

    if (checklist) {

        const checkboxes = checklist.querySelectorAll(
            'input[type="checkbox"]'
        );

        const progressMessage = document.createElement("p");

        progressMessage.className = "document-progress";

        checklist.insertAdjacentElement(
            "afterend",
            progressMessage
        );

        function updateDocumentProgress() {

            const total = checkboxes.length;

            const completed = Array.from(checkboxes)
                .filter(checkbox => checkbox.checked).length;

            progressMessage.textContent =
                "Documents checked: " + completed + " / " + total;

        }

        checkboxes.forEach(checkbox => {

            checkbox.addEventListener(
                "change",
                updateDocumentProgress
            );

        });

        updateDocumentProgress();

    }

});

// ==========================================
// EDU BRIDGE AI - NOTICE SIMPLIFIER
// ==========================================


// ==========================================
// EDU BRIDGE AI - CONNECTED NOTICE SIMPLIFIER
// ==========================================

document.addEventListener("DOMContentLoaded", () => {
    const noticeInput = document.getElementById("noticeInput");
    const noticeLanguage = document.getElementById("noticeLanguage");
    const simplifyButton = document.getElementById("simplifyNoticeBtn");
    const noticeError = document.getElementById("noticeError");
    const noticeOutput = document.getElementById("noticeOutput");

    if (!noticeInput || !simplifyButton || !noticeOutput) return;

    simplifyButton.addEventListener("click", async () => {
        const notice = noticeInput.value.trim();
        const language = noticeLanguage.value;

        noticeError.style.display = "none";

        if (!notice) {
            noticeError.textContent = "Please paste a college notice first.";
            noticeError.style.display = "block";
            return;
        }

        simplifyButton.disabled = true;
        simplifyButton.textContent = "Simplifying...";
        noticeOutput.textContent = "Please wait. AI is simplifying your notice...";

        try {
            const response = await fetch("/api/simplify-notice", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    notice: notice,
                    language: language
                })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.message || "Unable to simplify the notice.");
            }

            noticeOutput.innerHTML = "";

const formattedNotice = document.createElement("div");

formattedNotice.className = "formatted-notice";

formattedNotice.innerHTML = result.summary
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
    .replace(/^#{1,3}\s+(.*)$/gm, "<h3>$1</h3>")
    .replace(/^\s*[-*]\s+(.*)$/gm, "<li>$1</li>")
    .replace(/(<li>.*<\/li>\n?)+/g, "<ul>$&</ul>")
    .replace(/\n/g, "<br>");

noticeOutput.appendChild(formattedNotice);
noticeOutput.style.display = "block";
            noticeOutput.style.display = "block";

        } catch (error) {
            noticeOutput.textContent = "";
            noticeError.textContent = error.message;
            noticeError.style.display = "block";

        } finally {
            simplifyButton.disabled = false;
            simplifyButton.textContent = "Simplify Notice";
        }
    });
});

// ==========================================
// EDUBRIDGE AI - STUDENT PROFILE FUNCTIONALITY
// ==========================================

document.addEventListener("DOMContentLoaded", () => {
    const profileForm = document.getElementById("studentProfileForm");
    const profileMessage = document.getElementById("profileMessage");

    if (!profileForm) return;

    // Load previously saved profile
    const savedProfile = localStorage.getItem("edubridgeStudentProfile");

    if (savedProfile) {
        const profile = JSON.parse(savedProfile);

        Object.keys(profile).forEach(key => {
            const field = document.getElementById(key);
            if (field) field.value = profile[key];
        });
    }

    // Save student profile
    profileForm.addEventListener("submit", (event) => {
        event.preventDefault();

        const profile = {
            studentName: document.getElementById("studentName").value.trim(),
            studentEmail: document.getElementById("studentEmail").value.trim(),
            studentPhone: document.getElementById("studentPhone").value.trim(),
            educationLevel: document.getElementById("educationLevel").value,
            studentState: document.getElementById("studentState").value.trim(),
            studentCity: document.getElementById("studentCity").value.trim(),
            studentCourse: document.getElementById("studentCourse").value.trim()
        };

        localStorage.setItem(
            "edubridgeStudentProfile",
            JSON.stringify(profile)
        );

        profileMessage.textContent = "Your profile has been saved successfully!";
    });
});

// ==========================================
// EDUBRIDGE AI - CHATBOT FUNCTIONALITY
// ==========================================

document.addEventListener("DOMContentLoaded", () => {
    const chatForm = document.getElementById("chatForm");
    const chatInput = document.getElementById("chatInput");
    const chatMessages = document.getElementById("chatMessages");
    const chatSendBtn = document.getElementById("chatSendBtn");

    if (!chatForm || !chatInput || !chatMessages) return;

    function addChatMessage(message, className) {
        const messageElement = document.createElement("div");
        messageElement.className = `chat-message ${className}`;
        messageElement.textContent = message;

        chatMessages.appendChild(messageElement);
        chatMessages.scrollTop = chatMessages.scrollHeight;

        return messageElement;
    }

    chatForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const message = chatInput.value.trim();

        if (!message) return;

        addChatMessage(message, "user-message");
        chatInput.value = "";

        chatSendBtn.disabled = true;
        chatSendBtn.textContent = "Sending...";

        const loadingMessage = addChatMessage(
            "EduBridge AI is thinking...",
            "bot-message"
        );

        try {
            
const languageSelector = document.getElementById("languageSelector");

const selectedLanguage = languageSelector
    ? languageSelector.value
    : "en";

const languageMap = {
    en: "English",
    hi: "Hindi",
    mr: "Marathi"
};

const response = await fetch("/api/chat", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        message: message,
        language: languageMap[selectedLanguage] || "English"
    })
});

            
        const result = await response.json();

            if (!response.ok) {
                throw new Error(result.message || "Unable to get an answer.");
            }

            loadingMessage.textContent = result.reply || "No answer received.";

        } catch (error) {
            loadingMessage.textContent = error.message;
        } finally {
            chatSendBtn.disabled = false;
            chatSendBtn.textContent = "Send ➤";
            chatInput.focus();
        }
    });
});

// ==========================================
// EDUBRIDGE AI - WEBSITE LANGUAGE SYSTEM
// ==========================================

document.addEventListener("DOMContentLoaded", () => {
    const languageSelector = document.getElementById("languageSelector");

    if (!languageSelector) return;


const translations = {
    en: {
        home: "Home",
        services: "Services",
        scholarships: "Scholarships",
        dashboard: "Dashboard",
        about: "About Us",
        assistant: "AI Assistant",
        heroTag: "YOUR FUTURE, OUR PRIORITY",
        heroTitle: "Bridging the Gap Between",
        heroSubtitle: "Students & Opportunities",
        heroDescription: "Discover scholarships, understand college admissions, simplify educational notices and explore opportunities with the power of Artificial Intelligence.",
        exploreServices: "Explore Services",
        askAssistant: "Ask AI Assistant",
servicesTag: "WHAT WE OFFER",
servicesTitle: "Everything Students Need",
servicesDescription: "One platform to make your educational journey easier.",
serviceScholarships: "Scholarships",
serviceScholarshipsDesc: "Discover scholarships, eligibility criteria and financial assistance opportunities.",
serviceAdmissions: "College Admissions",
serviceAdmissionsDesc: "Understand admission procedures, important dates and application requirements.",
serviceNotice: "Notice Simplifier",
serviceNoticeDesc: "Convert complicated educational notices into simple and understandable language.",
serviceDocuments: "Document Guide",
serviceDocumentsDesc: "Find out which documents are required for admissions and scholarships.",
serviceAssistant: "AI Student Assistant",
serviceAssistantDesc: "Get assistance with educational questions using Artificial Intelligence.",
serviceMultilingual: "Multilingual Support",
serviceMultilingualDesc: "Make educational information accessible through easy-to-understand languages.",
exploreMore: "Explore More →",
simplifyNotice: "Simplify Notice →",
viewDocuments: "View Documents →",
askAI: "Ask AI →",
learnMore: "Learn More →",
chatTitle: "EduBridge AI Assistant",
chatSubtitle: "Here to help you learn and grow",
chatWelcome: "Hello! 👋 I'm your EduBridge AI Assistant. Ask me anything about education, scholarships or college admissions!",
chatPlaceholder: "Ask your question here...",
chatSend: "Send ➤",
chatThinking: "EduBridge AI is thinking..."
    },

    hi: {
        home: "होम",
        services: "सेवाएँ",
        scholarships: "छात्रवृत्तियाँ",
        dashboard: "छात्र डैशबोर्ड",
        about: "हमारे बारे में",
        assistant: "AI सहायक",
        heroTag: "आपका भविष्य, हमारी प्राथमिकता",
        heroTitle: "दूरी कम कर रहे हैं",
        heroSubtitle: "छात्रों और अवसरों के बीच",
        heroDescription: "छात्रवृत्तियाँ खोजें, कॉलेज प्रवेश प्रक्रिया समझें, शैक्षणिक सूचनाओं को सरल बनाएँ और आर्टिफिशियल इंटेलिजेंस की मदद से नए अवसर तलाशें।",
        exploreServices: "सेवाएँ देखें",
       askAssistant: "AI सहायक से पूछें",
servicesTag: "हमारी सेवाएँ",
servicesTitle: "छात्रों के लिए सभी सुविधाएँ",
servicesDescription: "आपकी शैक्षिक यात्रा को आसान बनाने के लिए एक मंच।",
serviceScholarships: "छात्रवृत्तियाँ",
serviceScholarshipsDesc: "छात्रवृत्तियाँ, पात्रता मानदंड और वित्तीय सहायता के अवसर खोजें।",
serviceAdmissions: "कॉलेज प्रवेश",
serviceAdmissionsDesc: "प्रवेश प्रक्रिया, महत्वपूर्ण तिथियाँ और आवेदन की आवश्यकताएँ समझें।",
serviceNotice: "सूचना सरलकर्ता",
serviceNoticeDesc: "जटिल शैक्षणिक सूचनाओं को सरल और समझने योग्य भाषा में बदलें।",
serviceDocuments: "दस्तावेज़ मार्गदर्शिका",
serviceDocumentsDesc: "जानें कि प्रवेश और छात्रवृत्ति के लिए कौन से दस्तावेज़ आवश्यक हैं।",
serviceAssistant: "AI छात्र सहायक",
serviceAssistantDesc: "कृत्रिम बुद्धिमत्ता की मदद से शैक्षणिक प्रश्नों के उत्तर पाएँ।",
serviceMultilingual: "बहुभाषी सहायता",
serviceMultilingualDesc: "शैक्षणिक जानकारी को सरल भाषाओं में उपलब्ध बनाएँ।",
exploreMore: "और जानें →",
simplifyNotice: "सूचना सरल करें →",
viewDocuments: "दस्तावेज़ देखें →",
askAI: "AI से पूछें →",
learnMore: "और जानें →",
chatTitle: "EduBridge AI सहायक",
chatSubtitle: "आपको सीखने और आगे बढ़ने में मदद करने के लिए",
chatWelcome: "नमस्ते! 👋 मैं आपका EduBridge AI सहायक हूँ। शिक्षा, छात्रवृत्ति और कॉलेज प्रवेश के बारे में पूछें!",
chatPlaceholder: "अपना प्रश्न यहाँ लिखें...",
chatSend: "भेजें ➤",
chatThinking: "EduBridge AI सोच रहा है..."
    },

    mr: {
        home: "मुख्यपृष्ठ",
        services: "सेवा",
        scholarships: "शिष्यवृत्ती",
        dashboard: "विद्यार्थी डॅशबोर्ड",
        about: "आमच्याबद्दल",
        assistant: "AI सहाय्यक",
        heroTag: "तुमचे भविष्य, आमचे प्राधान्य",
        heroTitle: "दरी कमी करत आहोत",
        heroSubtitle: "विद्यार्थी आणि संधी यांच्यातील",
        heroDescription: "शिष्यवृत्ती शोधा, महाविद्यालयीन प्रवेश प्रक्रिया समजून घ्या, शैक्षणिक सूचना सोप्या भाषेत समजून घ्या आणि कृत्रिम बुद्धिमत्तेच्या मदतीने नवीन संधी शोधा.",
        exploreServices: "सेवा पाहा",
       askAssistant: "AI सहाय्यकाला विचारा",
servicesTag: "आमच्या सेवा",
servicesTitle: "विद्यार्थ्यांसाठी सर्व सुविधा",
servicesDescription: "तुमचा शैक्षणिक प्रवास सोपा करण्यासाठी एक व्यासपीठ.",
serviceScholarships: "शिष्यवृत्ती",
serviceScholarshipsDesc: "शिष्यवृत्ती, पात्रता निकष आणि आर्थिक मदतीच्या संधी शोधा.",
serviceAdmissions: "महाविद्यालयीन प्रवेश",
serviceAdmissionsDesc: "प्रवेश प्रक्रिया, महत्त्वाच्या तारखा आणि अर्जाच्या आवश्यकता समजून घ्या.",
serviceNotice: "सूचना सोप्या भाषेत",
serviceNoticeDesc: "कठीण शैक्षणिक सूचना सोप्या आणि समजण्यासारख्या भाषेत बदला.",
serviceDocuments: "कागदपत्र मार्गदर्शक",
serviceDocumentsDesc: "प्रवेश आणि शिष्यवृत्तीसाठी आवश्यक कागदपत्रे जाणून घ्या.",
serviceAssistant: "AI विद्यार्थी सहाय्यक",
serviceAssistantDesc: "कृत्रिम बुद्धिमत्तेच्या मदतीने शैक्षणिक प्रश्नांची उत्तरे मिळवा.",
serviceMultilingual: "बहुभाषिक सुविधा",
serviceMultilingualDesc: "शैक्षणिक माहिती सोप्या भाषांमध्ये उपलब्ध करा.",
exploreMore: "अधिक जाणून घ्या →",
simplifyNotice: "सूचना सोप्या करा →",
viewDocuments: "कागदपत्रे पहा →",
askAI: "AI ला विचारा →",
learnMore: "अधिक जाणून घ्या →",
chatTitle: "EduBridge AI सहाय्यक",
chatSubtitle: "तुम्हाला शिकण्यासाठी आणि प्रगती करण्यासाठी मदत",
chatWelcome: "नमस्कार! 👋 मी तुमचा EduBridge AI सहाय्यक आहे. शिक्षण, शिष्यवृत्ती आणि महाविद्यालयीन प्रवेशाबद्दल विचारा!",
chatPlaceholder: "तुमचा प्रश्न येथे लिहा...",
chatSend: "पाठवा ➤",
chatThinking: "EduBridge AI विचार करत आहे..."
    }
};

   
function changeWebsiteLanguage(language) {
    const selectedTranslations = translations[language];

    if (!selectedTranslations) return;

    // Translate normal website text
    document.querySelectorAll("[data-translate]").forEach(element => {
        const key = element.getAttribute("data-translate");

        if (selectedTranslations[key]) {
            element.textContent = selectedTranslations[key];
        }
    });

    // Translate input placeholders
    document.querySelectorAll("[data-translate-placeholder]").forEach(element => {
        const key = element.getAttribute("data-translate-placeholder");

        if (selectedTranslations[key]) {
            element.placeholder = selectedTranslations[key];
        }
    });

    // Save selected language
    localStorage.setItem("edubridgeLanguage", language);
}
// Change language when the dropdown is used
languageSelector.addEventListener("change", function () {
    changeWebsiteLanguage(this.value);
});

// Restore previously selected language
const savedLanguage = localStorage.getItem("edubridgeLanguage") || "en";

languageSelector.value = savedLanguage;
changeWebsiteLanguage(savedLanguage);});