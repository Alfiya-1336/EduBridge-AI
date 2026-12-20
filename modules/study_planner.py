
import time
from google.genai import errors


def generate_study_plan(client, subject, topics, exam_date, hours_per_day, language):
    prompt = f"""
    You are an expert student study planner.

    Create a practical day-by-day study plan using these details:

    Subject: {subject}
    Topics to study: {topics}
    Exam date: {exam_date}
    Available study time per day: {hours_per_day} hours
    Language: {language}

    Requirements:
    1. Divide the topics across the available days.
    2. Include revision time.
    3. Include practice questions.
    4. Keep the daily workload realistic.
    5. Clearly mention the day and its tasks.
    6. Respond in the requested language.
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )
            return response.text

        except errors.APIError as e:
            if e.code == 503 and attempt < 2:
                time.sleep(5)
            else:
                raise

    return "Unable to generate study plan. Please try again."
