import time
from datetime import date
from google.genai import errors


def generate_study_plan(client, subject, topics, exam_date, hours_per_day, language):

    today = date.today()
    exam = date.fromisoformat(str(exam_date))
    available_days = (exam - today).days

    if available_days <= 0:
        return "Please select a future exam date."

    prompt = f"""
    You are an expert student study planner.

    Create a practical day-by-day study plan using these details:

    Subject: {subject}
    Topics to study: {topics}
    Today's date: {today}
    Exam date: {exam_date}
    Available study days: {available_days}
    Available study time per day: {hours_per_day} hours
    Language: {language}

    Requirements:

    1. Complete all topics within {available_days} days.
    2. Start the study plan from {today}.
    3. Finish the study plan before {exam_date}.
    4. Include revision time.
    5. Include practice questions.
    6. Keep the daily workload realistic.
    7. Clearly mention each day's date and tasks.
    8. Do not exceed {hours_per_day} study hours per day.
    9. Respond in the requested language.
    10. Do not exceed the available study days.
    11. Use simple headings and numbered tasks.
    12. Avoid unnecessary markdown symbols.
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text

        except errors.APIError as e:
            if e.code == 503 and attempt < 2:
                time.sleep(5)
            else:
                raise

    return "Unable to generate study plan. Please try again."