import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI Study Plan Generator", page_icon="📚")
st.title("📚 AI Study Plan Generator")
st.write("Create a simple study plan based on your topic and available time.")

topic = st.text_input("What do you want to learn?", placeholder="Example: Python basics")
minutes = st.number_input("Study time per day (minutes)", min_value=15, max_value=300, value=60, step=15)
days = st.slider("Plan length (days)", min_value=3, max_value=14, value=7)

if st.button("Generate study plan"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            try:
                client = OpenAI(api_key=api_key)
                response = client.responses.create(
                    model="gpt-4.1-mini",
                    input=(
                        f"Create a beginner-friendly {days}-day study plan for: {topic}. "
                        f"The learner has {minutes} minutes per day. "
                        "Use a Markdown table with day, topic, practical task and revision. "
                        "Keep the workload realistic. End with a reminder to verify course-specific requirements."
                    ),
                )
                st.markdown(response.output_text)
            except Exception as error:
                st.error("The AI request failed. Check your API key, internet connection and account access.")
                st.caption(f"Technical detail: {error}")
        else:
            st.info("Sample mode: no OPENAI_API_KEY was found. This is an example plan, not an AI-generated response.")
            st.markdown(f"### Sample {days}-day plan for {topic}")
            for day in range(1, days + 1):
                st.write(f"**Day {day}:** Learn one small {topic} concept, practise it for {minutes - 10} minutes, then revise for 10 minutes.")

st.caption("Review the plan and adjust it to your syllabus, level and deadlines.")
