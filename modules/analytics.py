
import streamlit as st
import pandas as pd


def show_analytics(weekly_hours, completed, pending):

    st.header("📊 Progress Analytics")
    st.write("Track your learning progress and study performance.")

    # Weekly study hours
    st.subheader("📅 Weekly Study Hours")

    weekly_data = pd.DataFrame({
        "Day": [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"
        ],
        "Study Hours": weekly_hours
    })

    st.bar_chart(
        weekly_data.set_index("Day")
    )

    total_hours = sum(weekly_hours)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Study Hours", f"{total_hours} hrs")
    col2.metric("Completed Tasks", completed)
    col3.metric("Pending Tasks", pending)

    # Task completion
    st.divider()

    st.subheader("✅ Task Completion")

    total_tasks = completed + pending

    if total_tasks > 0:
        progress = completed / total_tasks
    else:
        progress = 0

    st.progress(progress)

    st.write(f"Overall Completion: {progress * 100:.0f}%")

    if total_tasks == 0:
        st.info("Generate a checklist to start tracking your progress.")
    elif completed == total_tasks:
        st.success("Congratulations! All tasks completed! 🎉")
    else:
        st.info("Keep learning! Every small step counts. 🎓")
