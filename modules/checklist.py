
import time


# Predefined fallback checklists
FALLBACK_CHECKLISTS = {
    "Scholarship Application": {
        "English": [
            "Check the scholarship eligibility criteria.",
            "Collect your Aadhaar card or identity proof.",
            "Arrange your income certificate, if required.",
            "Collect your latest marksheet.",
            "Keep your bank account details ready.",
            "Prepare your passport-size photograph.",
            "Fill in the scholarship application form.",
            "Upload the required documents.",
            "Review all information before submission.",
            "Submit the application and save the acknowledgement."
        ],
        "Hindi": [
            "छात्रवृत्ति की पात्रता जांचें।",
            "आधार कार्ड या पहचान पत्र तैयार रखें।",
            "आवश्यकता होने पर आय प्रमाण पत्र तैयार रखें।",
            "अपनी नवीनतम मार्कशीट रखें।",
            "बैंक खाते की जानकारी तैयार रखें।",
            "पासपोर्ट साइज फोटो तैयार रखें।",
            "छात्रवृत्ति आवेदन फॉर्म भरें।",
            "जरूरी दस्तावेज अपलोड करें।",
            "सभी जानकारी दोबारा जांचें।",
            "फॉर्म जमा करके रसीद सुरक्षित रखें।"
        ],
        "Marathi": [
            "शिष्यवृत्तीची पात्रता तपासा.",
            "आधार कार्ड किंवा ओळखपत्र तयार ठेवा.",
            "आवश्यक असल्यास उत्पन्नाचा दाखला तयार ठेवा.",
            "नवीनतम गुणपत्रिका तयार ठेवा.",
            "बँक खात्याची माहिती तयार ठेवा.",
            "पासपोर्ट आकाराचा फोटो तयार ठेवा.",
            "शिष्यवृत्ती अर्ज भरा.",
            "आवश्यक कागदपत्रे अपलोड करा.",
            "सर्व माहिती पुन्हा तपासा.",
            "अर्ज जमा करून पावती जतन करा."
        ]
    },

    "Admission Process": {
        "English": [
            "Select your preferred course and college.",
            "Check the admission eligibility criteria.",
            "Check the application deadline.",
            "Prepare your academic marksheets.",
            "Keep identity and address proof ready.",
            "Fill in the admission application form.",
            "Upload the required documents.",
            "Check the merit list or entrance exam result.",
            "Pay the admission fee if selected.",
            "Save your admission confirmation."
        ],
        "Hindi": [
            "अपना पसंदीदा कोर्स और कॉलेज चुनें।",
            "प्रवेश की पात्रता जांचें।",
            "आवेदन की अंतिम तिथि जांचें।",
            "शैक्षणिक मार्कशीट तैयार रखें।",
            "पहचान और पते का प्रमाण तैयार रखें।",
            "प्रवेश आवेदन फॉर्म भरें।",
            "जरूरी दस्तावेज अपलोड करें।",
            "मेरिट लिस्ट या प्रवेश परीक्षा का परिणाम जांचें।",
            "चयन होने पर प्रवेश शुल्क जमा करें।",
            "प्रवेश की पुष्टि सुरक्षित रखें।"
        ],
        "Marathi": [
            "तुमचा आवडता अभ्यासक्रम आणि महाविद्यालय निवडा.",
            "प्रवेशाची पात्रता तपासा.",
            "अर्जाची अंतिम तारीख तपासा.",
            "शैक्षणिक गुणपत्रिका तयार ठेवा.",
            "ओळखपत्र आणि पत्त्याचा पुरावा तयार ठेवा.",
            "प्रवेश अर्ज भरा.",
            "आवश्यक कागदपत्रे अपलोड करा.",
            "गुणवत्ता यादी किंवा प्रवेश परीक्षेचा निकाल तपासा.",
            "निवड झाल्यास प्रवेश शुल्क भरा.",
            "प्रवेशाची पुष्टी जतन करा."
        ]
    },

    "Document Verification": {
        "English": [
            "Keep your original identity proof ready.",
            "Arrange your educational certificates.",
            "Collect your previous year marksheets.",
            "Keep your address proof ready.",
            "Arrange your income certificate if required.",
            "Prepare passport-size photographs.",
            "Arrange your transfer certificate if required.",
            "Check that document details are correct.",
            "Keep photocopies of all documents.",
            "Verify the official institution requirements."
        ],
        "Hindi": [
            "मूल पहचान पत्र तैयार रखें।",
            "शैक्षणिक प्रमाण पत्र तैयार रखें।",
            "पिछले वर्ष की मार्कशीट रखें।",
            "पते का प्रमाण तैयार रखें।",
            "जरूरत होने पर आय प्रमाण पत्र रखें।",
            "पासपोर्ट साइज फोटो तैयार रखें।",
            "जरूरत होने पर ट्रांसफर सर्टिफिकेट रखें।",
            "सभी दस्तावेजों की जानकारी जांचें।",
            "सभी दस्तावेजों की फोटोकॉपी रखें।",
            "संस्थान की आधिकारिक आवश्यकताएं जांचें।"
        ],
        "Marathi": [
            "मूळ ओळखपत्र तयार ठेवा.",
            "शैक्षणिक प्रमाणपत्रे तयार ठेवा.",
            "मागील वर्षाच्या गुणपत्रिका तयार ठेवा.",
            "पत्त्याचा पुरावा तयार ठेवा.",
            "आवश्यक असल्यास उत्पन्नाचा दाखला ठेवा.",
            "पासपोर्ट आकाराचे फोटो तयार ठेवा.",
            "आवश्यक असल्यास ट्रान्सफर सर्टिफिकेट ठेवा.",
            "सर्व कागदपत्रांवरील माहिती तपासा.",
            "सर्व कागदपत्रांच्या छायांकित प्रती ठेवा.",
            "संस्थेच्या अधिकृत आवश्यकता तपासा."
        ]
    }
}


def generate_checklist(client, topic, language):

    guidelines = {
        "Scholarship Application": """
        Create a scholarship application checklist.
        Include eligibility, application form and documents.
        """,

        "Admission Process": """
        Create an admission checklist.
        Include course selection, eligibility and admission steps.
        """,

        "Document Verification": """
        Create a document verification checklist.
        Include identity, educational and supporting documents.
        """
    }

    prompt = f"""
    Create a simple student checklist.

    Topic: {topic}
    Language: {language}

    Guidelines: {guidelines.get(topic, topic)}

    Return only numbered tasks.
    Do not invent official requirements.
    """

    try:
        for attempt in range(3):

            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

                if response.text and response.text.strip():
                    return response.text

                break

            except Exception as e:
                error = str(e)

                # Do not retry when daily quota is exhausted.
                if "429" in error or "RESOURCE_EXHAUSTED" in error:
                    break

                # Retry temporary server errors.
                if "503" in error or "UNAVAILABLE" in error:
                    if attempt < 2:
                        time.sleep(2 ** (attempt + 1))
                        continue

                break

    except Exception:
        pass

    # Fallback checklist: no Gemini API request required.
    selected_language = FALLBACK_CHECKLISTS.get(topic, {}).get(
        language,
        FALLBACK_CHECKLISTS.get(topic, {}).get("English", [])
    )

    if selected_language:
        return "\n".join(
            f"{i + 1}. {task}"
            for i, task in enumerate(selected_language)
        )

    return "\n".join([
        "1. Understand your requirements.",
        "2. Collect the necessary information.",
        "3. Prepare the required documents.",
        "4. Complete the application process.",
        "5. Review and verify all information."
    ])
