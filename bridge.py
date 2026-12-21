import sys
import json
import os

from module.scholarship_matcher import match_scholarships
from modules.checklist import generate_checklist
from modules.assistant_fallback import get_fallback_answer

sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


def main():
    request = json.load(sys.stdin)
    action = request["action"]
    data = request.get("data", {})

    if action == "scholarships":
        result = match_scholarships(data)

    elif action == "checklist":
        result = generate_checklist(
            None,
            data.get("topic", "Scholarship Application"),
            data.get("language", "English")
        )

    elif action == "fallback":
        result = get_fallback_answer(
            data.get("message", ""),
            data.get("language", "English")
        )

    elif action == "study_plan":
        from google import genai
        from modules.study_planner import generate_study_plan

        client = genai.Client(
            api_key=os.environ["GEMINI_API_KEY"]
        )

        result = generate_study_plan(
            client,
            data["subject"],
            data["topics"],
            data["exam_date"],
            data["hours_per_day"],
            data.get("language", "English")
        )

    else:
        raise ValueError("Unknown action")

    print(json.dumps(result, ensure_ascii=True))


if __name__ == "__main__":
    main()