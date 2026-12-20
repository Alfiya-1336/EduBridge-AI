
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

from modules.checklist import generate_checklist
from modules.study_planner import generate_study_plan
from modules.analytics import show_analytics
from modules.assistant_fallback import get_fallback_answer


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="EduBridge AI",
    page_icon="🎓",
    layout="wide"
)

load_dotenv()

st.title("🎓 EduBridge AI")
st.caption("Your AI-powered student learning companion")


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

defaults = {
    "assistant_answer": "",
    "checklist_tasks": [],
    "checklist_generation": 0,
    "checklists_generated": 0,
    "questions_asked": 0,
    "student_profile": {},
    "study_plan": "",
    "weekly_hours": [0.0] * 7
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# GEMINI API CONNECTION
# --------------------------------------------------

api_key = os.getenv("GEMINI_API_KEY")

client = None

if api_key:
    try:
        client = genai.Client(api_key=api_key)
    except Exception:
        client = None


# --------------------------------------------------
# NAVIGATION TABS
# --------------------------------------------------

(
    dashboard_tab,
    assistant_tab,
    checklist_tab,
    profile_tab,
    planner_tab,
    tracker_tab,
    analytics_tab
) = st.tabs([
    "🏠 Student Dashboard",
    "🤖 AI Assistant",
    "📋 Smart Checklist",
    "👤 Student Profile",
    "📅 Study Planner",
    "⏱️ Study Tracker",
    "📊 Progress Analytics"
])


# --------------------------------------------------
# 1. STUDENT DASHBOARD
# --------------------------------------------------

with dashboard_tab:

    st.header("🏠 Student Dashboard")

    profile = st.session_state.student_profile

    if profile:
        st.subheader(
            f"Welcome, {profile.get('name', 'Student')}! 👋"
        )
    else:
        st.subheader("Welcome, Student! 👋")

    st.write("Your personal AI-powered learning companion.")

    total_tasks = len(st.session_state.checklist_tasks)

    generation = st.session_state.checklist_generation

    completed_tasks = sum(
        1 for i in range(total_tasks)
        if st.session_state.get(
            f"task_{generation}_{i}", False
        )
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Questions Asked",
        st.session_state.questions_asked
    )

    col2.metric(
        "Checklists Generated",
        st.session_state.checklists_generated
    )

    col3.metric(
        "Tasks Completed",
        completed_tasks
    )

    st.divider()

    st.subheader("📈 Your Learning Progress")

    if total_tasks > 0:

        progress = completed_tasks / total_tasks

        st.progress(progress)

        st.write(f"Completion: {progress * 100:.0f}%")

    else:
        st.info("Generate a checklist to start tracking progress.")


# --------------------------------------------------
# 2. MULTILINGUAL AI ASSISTANT
# --------------------------------------------------

with assistant_tab:

    st.header("🤖 Ask EduBridge AI")

    st.write(
        "Ask educational questions in your preferred language."
    )

    question = st.text_area(
        "Enter your question:",
        placeholder="Example: What is a scholarship?"
    )

    language = st.selectbox(
        "Choose answer language:",
        ["English", "Hindi", "Marathi"],
        key="assistant_language"
    )

    if st.button("Generate Answer", key="ask_ai"):

        if question.strip():

            try:

                if client is None:
                    raise Exception("Gemini API is unavailable.")

                with st.spinner("EduBridge AI is thinking..."):

                    prompt = f"""
                    You are EduBridge AI, a helpful educational assistant.

                    Answer the following educational question
                    clearly and accurately.

                    Question: {question}

                    Respond entirely in {language}.

                    Use simple words and examples wherever helpful.
                    Do not invent official educational rules.
                    """

                    response = client.models.generate_content(
                        model="gemini-3.8-flash",
                        contents=prompt
                    )

                    if not response.text:
                        raise Exception("Empty response from Gemini.")

                    st.session_state.assistant_answer = response.text

                st.session_state.questions_asked += 1

            except Exception:

                st.warning(
                    "Gemini AI is unavailable. "
                    "Using the offline assistant."
                )

                st.session_state.assistant_answer = (
                    get_fallback_answer(question, language)
                )

                st.session_state.questions_asked += 1

        else:

            st.warning("Please enter a question.")

    if st.session_state.assistant_answer:

        st.subheader("💡 AI Answer")

        st.write(st.session_state.assistant_answer)


# --------------------------------------------------
# 3. SMART CHECKLIST GENERATOR
# --------------------------------------------------

with checklist_tab:

    st.header("📋 Smart Administrative Checklist")

    st.write(
        "Generate step-by-step checklists for student processes."
    )

    topic = st.selectbox(
        "Select the process:",
        [
            "Scholarship Application",
            "Admission Process",
            "Document Verification",
            "Other Topic"
        ],
        key="checklist_topic"
    )

    if topic == "Other Topic":

        custom_topic = st.text_input(
            "Enter your study topic:",
            placeholder="Example: Python Programming"
        )

        selected_topic = custom_topic.strip()

    else:

        selected_topic = topic

    checklist_language = st.selectbox(
        "Select checklist language:",
        ["English", "Hindi", "Marathi"],
        key="checklist_language"
    )

    if st.button(
        "Generate My Checklist",
        key="generate_checklist"
    ):

        if selected_topic:

            try:

                with st.spinner("Generating your checklist..."):

                    result = generate_checklist(
                        client,
                        selected_topic,
                        checklist_language
                    )

                    tasks = []

                    for line in result.splitlines():

                        line = line.strip()

                        if not line or line.startswith("#"):
                            continue

                        cleaned_line = line.lstrip(
                            "-•*0123456789.) "
                        ).strip()

                        if cleaned_line:
                            tasks.append(cleaned_line)

                    if tasks:

                        st.session_state.checklist_tasks = tasks

                        st.session_state.checklist_generation += 1

                        st.session_state.checklists_generated += 1

                    else:

                        st.warning(
                            "No checklist tasks were generated."
                        )

            except Exception as e:

                st.error(
                    f"Checklist generation failed: {e}"
                )

        else:

            st.warning("Please select or enter a process.")

    if st.session_state.checklist_tasks:

        st.divider()

        st.subheader("✅ Your Generated Checklist")

        generation = st.session_state.checklist_generation

        for i, task in enumerate(
            st.session_state.checklist_tasks
        ):

            st.checkbox(
                task,
                key=f"task_{generation}_{i}"
            )

        total = len(st.session_state.checklist_tasks)

        completed = sum(
            1 for i in range(total)
            if st.session_state.get(
                f"task_{generation}_{i}", False
            )
        )

        pending = total - completed

        st.progress(
            completed / total if total else 0
        )

        col1, col2 = st.columns(2)

        col1.metric("Completed Tasks", completed)

        col2.metric("Pending Tasks", pending)

        if completed == total:

            st.success(
                "🎉 Congratulations! All tasks completed!"
            )


# --------------------------------------------------
# 4. STUDENT PROFILE
# --------------------------------------------------

with profile_tab:

    st.header("👤 Student Profile")

    st.write("Create or update your student profile.")

    existing_profile = st.session_state.student_profile

    with st.form("student_profile_form"):

        name = st.text_input(
            "Full Name",
            value=existing_profile.get("name", "")
        )

        email = st.text_input(
            "Email Address",
            value=existing_profile.get("email", "")
        )

        course = st.text_input(
            "Course / Class",
            value=existing_profile.get("course", "")
        )

        college = st.text_input(
            "School / College",
            value=existing_profile.get("college", "")
        )

        languages = ["English", "Hindi", "Marathi"]

        preferred_language = st.selectbox(
            "Preferred Language",
            languages,
            index=(
                languages.index(
                    existing_profile.get("language", "English")
                )
                if existing_profile.get("language", "English")
                in languages
                else 0
            )
        )

        save_profile = st.form_submit_button("Save Profile")

        if save_profile:

            if name.strip():

                st.session_state.student_profile = {
                    "name": name.strip(),
                    "email": email.strip(),
                    "course": course.strip(),
                    "college": college.strip(),
                    "language": preferred_language
                }

                st.success(
                    "Student profile saved successfully!"
                )

            else:

                st.warning("Please enter your name.")

    if st.session_state.student_profile:

        st.divider()

        st.subheader("Your Saved Information")

        st.write(
            st.session_state.student_profile
        )


# --------------------------------------------------
# 5. STUDY PLANNER
# --------------------------------------------------

with planner_tab:

    st.header("📅 Smart Study Planner")

    st.write(
        "Create a personalized study plan for your exams."
    )

    with st.form("study_planner_form"):

        subject = st.text_input(
            "Subject",
            placeholder="Example: Computer Science"
        )

        topics = st.text_area(
            "Topics to study",
            placeholder="Enter topics separated by commas"
        )

        exam_date = st.date_input(
            "Exam Date"
        )

        hours_per_day = st.number_input(
            "Study Hours Per Day",
            min_value=1,
            max_value=12,
            value=3
        )

        planner_language = st.selectbox(
            "Plan Language",
            ["English", "Hindi", "Marathi"],
            key="planner_language"
        )

        generate_plan = st.form_submit_button(
            "Generate Study Plan"
        )

        if generate_plan:

            if subject.strip() and topics.strip():

                try:

                    with st.spinner("Creating your study plan..."):

                        result = generate_study_plan(
                            client,
                            subject,
                            topics,
                            exam_date,
                            hours_per_day,
                            planner_language
                        )

                        st.session_state.study_plan = result

                except Exception as e:

                    st.error(
                        f"Study plan generation failed: {e}"
                    )

            else:

                st.warning(
                    "Please enter subject and topics."
                )

    if st.session_state.study_plan:

        st.divider()

        st.subheader("📖 Your Study Plan")

        st.write(st.session_state.study_plan)


# --------------------------------------------------
# 6. STUDY TIME TRACKER
# --------------------------------------------------

with tracker_tab:

    st.header("⏱️ Study Time Tracker")

    st.write(
        "Track your daily study hours."
    )

    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    selected_day = st.selectbox(
        "Select Day",
        days
    )

    study_hours = st.number_input(
        "Enter Study Hours",
        min_value=0.0,
        max_value=24.0,
        value=1.0,
        step=0.5
    )

    if st.button("Save Study Time"):

        day_index = days.index(selected_day)

        st.session_state.weekly_hours[day_index] += study_hours

        st.success(
            f"{study_hours} study hours added for {selected_day}!"
        )

    st.divider()

    st.subheader("📊 Weekly Study Record")

    for day, hours in zip(
        days,
        st.session_state.weekly_hours
    ):

        st.write(f"**{day}:** {hours:.1f} hours")

    total_hours = sum(st.session_state.weekly_hours)

    st.metric(
        "Total Weekly Study Hours",
        f"{total_hours:.1f} hours"
    )


# --------------------------------------------------
# 7. PROGRESS ANALYTICS
# --------------------------------------------------

with analytics_tab:

    st.header("📊 Progress Analytics")

    st.write(
        "Analyze your study habits and checklist progress."
    )

    total_tasks = len(st.session_state.checklist_tasks)

    generation = st.session_state.checklist_generation

    completed_tasks = sum(
        1 for i in range(total_tasks)
        if st.session_state.get(
            f"task_{generation}_{i}", False
        )
    )

    pending_tasks = total_tasks - completed_tasks

    try:

        show_analytics(
            st.session_state.weekly_hours,
            completed_tasks,
            pending_tasks
        )

    except Exception as e:

        st.error(
            f"Analytics display error: {e}"
        )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Questions Asked",
        st.session_state.questions_asked
    )

    col2.metric(
        "Completed Tasks",
        completed_tasks
    )

    col3.metric(
        "Pending Tasks",
        pending_tasks
    )

    st.subheader("📚 Weekly Study Hours")

    st.write(
        f"Total study time: {sum(st.session_state.weekly_hours):.1f} hours"
    )

    st.progress(
        min(sum(st.session_state.weekly_hours) / 40, 1.0)
    )

    st.caption(
        "Weekly progress based on a 40-hour study goal."
    )


# --------------------------------------------------
# END OF EDUBRIDGE AI
# --------------------------------------------------

st.divider()

st.caption(
    "🎓 EduBridge AI | Making Education and Opportunities Accessible to Every Student."
)
