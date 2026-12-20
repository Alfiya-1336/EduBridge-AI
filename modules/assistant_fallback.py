
def get_fallback_answer(question, language="English"):
    question = question.lower().strip()

    answers = {
        "scholarship": {
            "English": (
                "A scholarship is financial assistance given to "
                "students to support their education. Eligibility "
                "may depend on academic performance, family income "
                "and government or institution rules."
            ),
            "Hindi": (
                "छात्रवृत्ति विद्यार्थियों को उनकी शिक्षा में "
                "आर्थिक सहायता देने के लिए दी जाती है। इसकी "
                "पात्रता अंकों, पारिवारिक आय और नियमों पर निर्भर "
                "कर सकती है।"
            ),
            "Marathi": (
                "शिष्यवृत्ती विद्यार्थ्यांना शिक्षणासाठी "
                "आर्थिक मदत देते. तिची पात्रता गुण, कौटुंबिक "
                "उत्पन्न आणि संबंधित नियमांवर अवलंबून असू शकते."
            )
        },
        "documents": {
            "English": (
                "Common scholarship documents include Aadhaar "
                "or identity proof, income certificate, previous "
                "marksheet, bank details, photograph and application "
                "form. Check the official scholarship guidelines."
            ),
            "Hindi": (
                "छात्रवृत्ति के लिए आमतौर पर आधार कार्ड, आय "
                "प्रमाण पत्र, पिछली मार्कशीट, बैंक विवरण, "
                "फोटो और आवेदन फॉर्म की आवश्यकता हो सकती है। "
                "आधिकारिक दिशानिर्देश जरूर जांचें।"
            ),
            "Marathi": (
                "शिष्यवृत्तीसाठी आधार कार्ड, उत्पन्नाचा दाखला, "
                "मागील गुणपत्रिका, बँक तपशील, फोटो आणि अर्ज "
                "आवश्यक असू शकतात. अधिकृत नियम तपासा."
            )
        },
        "admission": {
            "English": (
                "The admission process generally includes course "
                "selection, eligibility checking, application "
                "submission, document verification and fee payment. "
                "Check your institution's official instructions."
            ),
            "Hindi": (
                "प्रवेश प्रक्रिया में आमतौर पर कोर्स चुनना, "
                "पात्रता जांचना, आवेदन जमा करना, दस्तावेज "
                "सत्यापन और फीस जमा करना शामिल होता है।"
            ),
            "Marathi": (
                "प्रवेश प्रक्रियेमध्ये अभ्यासक्रम निवडणे, "
                "पात्रता तपासणे, अर्ज भरणे, कागदपत्रांची "
                "पडताळणी आणि शुल्क भरणे यांचा समावेश असतो."
            )
        }
    }

    if any(word in question for word in [
        "scholarship", "छात्रवृत्ति", "शिष्यवृत्ती"
    ]):
        topic = "scholarship"

    elif any(word in question for word in [
        "document", "documents", "कागजात",
        "दस्तावेज", "कागदपत्र"
    ]):
        topic = "documents"

    elif any(word in question for word in [
        "admission", "प्रवेश", "दाखिला"
    ]):
        topic = "admission"

    else:
        return {
            "English": (
                "The AI service is currently unavailable. "
                "Please try again later or check official "
                "educational guidelines."
            ),
            "Hindi": (
                "AI सेवा अभी उपलब्ध नहीं है। कृपया बाद में "
                "कोशिश करें या आधिकारिक शैक्षणिक दिशानिर्देश देखें।"
            ),
            "Marathi": (
                "AI सेवा सध्या उपलब्ध नाही. कृपया नंतर प्रयत्न "
                "करा किंवा अधिकृत शैक्षणिक मार्गदर्शक सूचना तपासा."
            )
        }.get(language, "AI service is unavailable.")

    return answers[topic].get(
        language,
        answers[topic]["English"]
    )
