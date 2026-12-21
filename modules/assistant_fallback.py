
def get_fallback_answer(question, language="English"):
    q = question.lower().strip()

    # Detect explicitly requested response language.
    if "in marathi" in q or "in मराठी" in q:
        language = "Marathi"
    elif "in hindi" in q or "in हिंदी" in q:
        language = "Hindi"

    # Remove language instructions before matching the topic.
    q = q.replace("in marathi", "").replace("in hindi", "").strip()

    answers = {
        "discovery": {
            "English": (
                "Undergraduate students can explore these scholarship categories:\n\n"
                "1. Merit-based scholarships: Based on academic performance.\n"
                "2. Need-based scholarships: Based on family income and financial need.\n"
                "3. Government scholarships: Offered through central and state schemes.\n"
                "4. Category-based scholarships: For eligible student groups.\n"
                "5. University scholarships: Offered by individual institutions.\n\n"
                "In India, students can explore the National Scholarship Portal "
                "(scholarships.gov.in) and their state scholarship portal. "
                "Check the official eligibility conditions and deadlines."
            ),
            "Hindi": (
                "स्नातक विद्यार्थी योग्यता आधारित, आय आधारित, सरकारी, "
                "श्रेणी आधारित और विश्वविद्यालय की छात्रवृत्तियों के लिए "
                "आवेदन कर सकते हैं। भारत में National Scholarship Portal "
                "और राज्य के आधिकारिक पोर्टल पर जानकारी देखें।"
            ),
            "Marathi": (
                "पदवीचे विद्यार्थी गुणवत्ता आधारित, उत्पन्न आधारित, सरकारी, "
                "प्रवर्ग आधारित आणि विद्यापीठाच्या शिष्यवृत्ती शोधू शकतात. "
                "भारतामध्ये National Scholarship Portal आणि राज्याच्या "
                "अधिकृत शिष्यवृत्ती पोर्टलवर माहिती तपासा."
            )
        },

        "eligibility": {
            "English": (
                "Scholarship eligibility may depend on academic marks, "
                "family income, course, education level, domicile and category. "
                "Some scholarships have minimum marks or income limits. "
                "Always check the official scheme guidelines."
            ),
            "Hindi": (
                "छात्रवृत्ति की पात्रता शैक्षणिक अंक, पारिवारिक आय, "
                "पाठ्यक्रम, शिक्षा स्तर और श्रेणी पर निर्भर कर सकती है। "
                "कुछ योजनाओं में न्यूनतम अंक और आय सीमा होती है। "
                "आधिकारिक नियम अवश्य जांचें।"
            ),
            "Marathi": (
                "शिष्यवृत्तीची पात्रता शैक्षणिक गुण, कौटुंबिक उत्पन्न, "
                "अभ्यासक्रम, शिक्षण स्तर आणि प्रवर्ग यांवर अवलंबून असते. "
                "काही योजनांमध्ये किमान गुण आणि उत्पन्न मर्यादा असते. "
                "अधिकृत नियम तपासा."
            )
        },

        "income": {
            "English": (
                "Students from low-income families may qualify for need-based "
                "scholarships. The income ceiling differs between schemes. "
                "An income certificate may be required. Check the specific "
                "scheme's official income limit before applying."
            ),
            "Hindi": (
                "कम आय वाले परिवारों के विद्यार्थी आवश्यकता आधारित "
                "छात्रवृत्ति के लिए पात्र हो सकते हैं। आय सीमा हर योजना "
                "में अलग होती है। आय प्रमाण पत्र की आवश्यकता हो सकती है।"
            ),
            "Marathi": (
                "कमी उत्पन्न असलेल्या कुटुंबातील विद्यार्थी गरज आधारित "
                "शिष्यवृत्तीसाठी पात्र ठरू शकतात. उत्पन्न मर्यादा प्रत्येक "
                "योजनेनुसार वेगळी असते. उत्पन्नाचा दाखला आवश्यक असू शकतो."
            )
        },

        "benefits": {
            "English": (
                "Scholarships may help pay tuition fees, examination fees, "
                "books, accommodation and other educational expenses. "
                "The amount and benefits depend on the particular scheme."
            ),
            "Hindi": (
                "छात्रवृत्ति से ट्यूशन फीस, परीक्षा शुल्क, किताबों, आवास "
                "और अन्य शैक्षणिक खर्चों में सहायता मिल सकती है। "
                "लाभ योजना के अनुसार अलग-अलग होते हैं।"
            ),
            "Marathi": (
                "शिष्यवृत्तीमुळे शिक्षण शुल्क, परीक्षा शुल्क, पुस्तके, "
                "निवास आणि इतर शैक्षणिक खर्चांसाठी मदत मिळू शकते. "
                "लाभ योजनेनुसार वेगवेगळे असतात."
            )
        },

        "documents": {
            "English": (
                "Common scholarship application documents include:\n"
                "1. Identity proof\n"
                "2. Income certificate, if required\n"
                "3. Previous academic marksheets\n"
                "4. Bank account details\n"
                "5. Photograph\n"
                "6. Admission or bonafide certificate\n\n"
                "The exact requirements depend on the scholarship."
            ),
            "Hindi": (
                "छात्रवृत्ति के लिए सामान्य दस्तावेजों में पहचान पत्र, "
                "आय प्रमाण पत्र, पिछली अंकसूची, बैंक विवरण, फोटो और "
                "प्रवेश प्रमाण पत्र शामिल हो सकते हैं। आवश्यकताएं योजना "
                "के अनुसार बदलती हैं।"
            ),
            "Marathi": (
                "शिष्यवृत्तीसाठी ओळखपत्र, उत्पन्नाचा दाखला, मागील "
                "गुणपत्रिका, बँक तपशील, फोटो आणि प्रवेशाचा दाखला "
                "आवश्यक असू शकतो. अचूक यादी योजनेनुसार बदलते."
            )
        },

        "application": {
            "English": (
                "A typical scholarship application involves:\n"
                "1. Finding a suitable scholarship.\n"
                "2. Checking eligibility.\n"
                "3. Registering on the official portal.\n"
                "4. Filling in the application form.\n"
                "5. Uploading the required documents.\n"
                "6. Reviewing and submitting before the deadline."
            ),
            "Hindi": (
                "छात्रवृत्ति आवेदन के लिए उपयुक्त योजना खोजें, पात्रता "
                "जांचें, आधिकारिक पोर्टल पर पंजीकरण करें, फॉर्म भरें, "
                "दस्तावेज अपलोड करें और अंतिम तिथि से पहले जमा करें।"
            ),
            "Marathi": (
                "योग्य शिष्यवृत्ती शोधा, पात्रता तपासा, अधिकृत पोर्टलवर "
                "नोंदणी करा, अर्ज भरा, कागदपत्रे अपलोड करा आणि "
                "अंतिम मुदतीपूर्वी अर्ज सादर करा."
            )
        },

        "application_status": {
            "English": (
                "After submitting a scholarship application, the usual next "
                "steps are:\n"
                "1. Save your application or reference number.\n"
                "2. Track the application on the official portal.\n"
                "3. Wait for document verification by the institution or authority.\n"
                "4. Respond if corrections or additional documents are requested.\n"
                "5. Check the final approval and payment status.\n\n"
                "The actual process depends on the scholarship scheme."
            ),
            "Hindi": (
                "आवेदन जमा करने के बाद आवेदन संख्या सुरक्षित रखें, "
                "आधिकारिक पोर्टल पर स्थिति देखें, दस्तावेज सत्यापन की "
                "प्रतीक्षा करें और यदि सुधार मांगे जाएं तो उन्हें पूरा करें। "
                "अंतिम मंजूरी और भुगतान की स्थिति भी जांचें।"
            ),
            "Marathi": (
                "अर्ज सादर केल्यानंतर अर्ज क्रमांक जतन करा, अधिकृत "
                "पोर्टलवर स्थिती तपासा, कागदपत्र पडताळणीची प्रतीक्षा करा "
                "आणि आवश्यक सुधारणा पूर्ण करा. मंजुरी व पेमेंटची स्थितीही तपासा."
            )
        },

        "admission": {
            "English": (
                "The general college admission process includes choosing "
                "a course, checking eligibility, completing the application, "
                "submitting documents, verifying details and following "
                "the institution's fee instructions."
            ),
            "Hindi": (
                "कॉलेज प्रवेश प्रक्रिया में पाठ्यक्रम चुनना, पात्रता जांचना, "
                "आवेदन भरना, दस्तावेज जमा करना और संस्थान के निर्देशों "
                "का पालन करना शामिल है।"
            ),
            "Marathi": (
                "महाविद्यालय प्रवेश प्रक्रियेत अभ्यासक्रम निवडणे, पात्रता "
                "तपासणे, अर्ज भरणे, कागदपत्रे सादर करणे आणि "
                "संस्थेच्या सूचनांचे पालन करणे समाविष्ट आहे."
            )
        },

        "out_of_scope": {
            "English": (
                "I'm EduBridge AI, an educational assistance chatbot. "
                "I can currently help with scholarships, eligibility, "
                "financial support, application procedures, documents "
                "and college admissions. I cannot reliably recommend "
                "products or answer unrelated questions yet."
            ),
            "Hindi": (
                "मैं EduBridge AI हूं और शिक्षा से जुड़े सवालों में मदद "
                "करता हूं। मैं छात्रवृत्ति, पात्रता, आर्थिक सहायता, "
                "दस्तावेज और कॉलेज प्रवेश के बारे में जानकारी दे सकता हूं।"
            ),
            "Marathi": (
                "मी EduBridge AI आहे. मी शिष्यवृत्ती, पात्रता, आर्थिक मदत, "
                "कागदपत्रे आणि महाविद्यालयीन प्रवेशासंबंधी प्रश्नांची "
                "मदत करू शकतो."
            )
        },

        "general": {
            "English": (
                "Hello! I'm EduBridge AI. I can help you with scholarship "
                "opportunities, eligibility, financial support, required "
                "documents, application status and college admissions. "
                "What would you like to know?"
            ),
            "Hindi": (
                "नमस्ते! मैं EduBridge AI हूं। मैं छात्रवृत्ति, पात्रता, "
                "आर्थिक सहायता, दस्तावेज और कॉलेज प्रवेश के बारे में "
                "आपकी मदद कर सकता हूं।"
            ),
            "Marathi": (
                "नमस्कार! मी EduBridge AI आहे. मी शिष्यवृत्ती, पात्रता, "
                "आर्थिक मदत, कागदपत्रे आणि महाविद्यालयीन प्रवेशाबद्दल "
                "तुमची मदत करू शकतो."
            )
        }
    }

    
# Match specific intents before broad intents.

    if any(word in q for word in [
    "after submitting", "after submission", "application status",
    "track my application", "application tracking",
    "what happens after", "verification status",
    "application rejected", "after i submit",
    "आवेदन जमा करने के बाद", "जमा करने के बाद क्या होता",
    "आवेदन की स्थिति", "आवेदन स्टेटस",
    "अर्ज सादर केल्यानंतर", "अर्जाची स्थिती",
    "अर्ज केल्यानंतर पुढे काय"
]):
        topic = "application_status"

    elif any(word in q for word in [
    "family income", "low income", "low-income",
    "income limit", "income criteria", "poor family",
    "financial condition", "income certificate",
    "कम आय", "कम आय वाले", "पारिवारिक आय",
    "परिवार की आय", "आय प्रमाण पत्र",
    "कमी उत्पन्न", "कौटुंबिक उत्पन्न",
    "उत्पन्नाचा दाखला"
]):
        topic = "income"

    elif any(word in q for word in [
    "undergraduate", "available scholarships",
    "scholarships available", "find scholarships",
    "scholarship opportunities", "scholarship list",
    "which scholarships", "what scholarships",
    "कौन सी छात्रवृत्ति", "कौन सी स्कॉलरशिप",
    "कोणत्या शिष्यवृत्ती"
]):
        topic = "discovery"

    elif any(word in q for word in [
    "eligibility", "eligible", "criteria", "qualification",
    "पात्रता", "योग्यता", "पात्र"
]):
        topic = "eligibility"

    elif any(word in q for word in [
    "benefit", "benefits", "amount", "financial assistance",
    "financial support", "how much money",
    "लाभ", "फायदे", "कितनी राशि", "कितनी रकम",
    "आर्थिक सहायता", "आर्थिक मदत"
]):
        topic = "benefits"

    elif any(word in q for word in [
    "document", "documents", "certificate", "कागजात",
    "दस्तावेज", "कागदपत्र", "कागदपत्रे"
]):
        topic = "documents"

    elif any(word in q for word in [
    "apply", "application process", "how to apply",
    "register", "आवेदन कैसे", "आवेदन प्रक्रिया",
    "अर्ज कसा", "अर्ज प्रक्रिया"
]):
        topic = "application"

    elif any(word in q for word in [
    "admission", "college", "प्रवेश", "दाखिला"
]):
        topic = "admission"

    elif any(word in q for word in [
    "laptop", "phone", "mobile", "weather",
    "recipe", "cricket", "football"
]):
        topic = "out_of_scope"

    elif any(word in q for word in [
    "scholarship", "छात्रवृत्ति", "शिष्यवृत्ती"
]):
        topic = "general"


    else:
        topic = "out_of_scope"

    return answers[topic].get(
    language,
    answers[topic]["English"]
)

