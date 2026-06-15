import streamlit as st
import pymupdf
from groq import Groq
import os
from dotenv import load_dotenv
import pandas as pd
import json
import plotly.express as px

load_dotenv()

st.set_page_config(page_title="HR System", page_icon="👥", layout="wide")

st.title("👥 AI Powered HR System")
st.subheader("Upload resumes and find the best candidates instantly")
st.divider()

def extract_text_from_pdf(pdf_file):
    doc = pymupdf.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def analyze_candidate(resume_text, job_description):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": "You are an expert HR analyst. Analyze this resume against the job description and respond ONLY with a JSON object.\n\nJob Description:\n" + job_description + "\n\nResume:\n" + resume_text[:3000] + "\n\nRespond with exactly this JSON:\n{\"name\": \"candidate name\", \"score\": 85, \"experience\": \"3 years\", \"skills_match\": [\"Python\", \"SQL\"], \"missing_skills\": [\"Java\"], \"strengths\": \"strong skills\", \"weaknesses\": \"lacks experience\", \"recommendation\": \"Shortlist\"}"}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

col1, col2 = st.columns(2)
with col1:
    st.markdown("### 📋 Job Description")
    job_description = st.text_area("Enter job requirements...", height=200, placeholder="We are looking for a Data Analyst with 2+ years experience in Python, SQL...")

with col2:
    st.markdown("### 📁 Upload Resumes")
    uploaded_files = st.file_uploader("Upload PDF resumes", type=["pdf"], accept_multiple_files=True)
    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} resume(s) uploaded!")

st.divider()

if st.button("🚀 Analyze All Candidates"):
    if not job_description:
        st.warning("Please enter a job description!")
    elif not uploaded_files:
        st.warning("Please upload at least one resume!")
    else:
        results = []
        progress = st.progress(0)
        status = st.empty()

        for i, pdf_file in enumerate(uploaded_files):
            status.text(f"Analyzing {pdf_file.name}...")
            progress.progress((i + 1) / len(uploaded_files))
            try:
                resume_text = extract_text_from_pdf(pdf_file)
                result_text = analyze_candidate(resume_text, job_description)
                result_text = result_text.strip()
                if result_text.startswith("```"):
                    result_text = result_text.split("```")[1]
                    if result_text.startswith("json"):
                        result_text = result_text[4:]
                result = json.loads(result_text)
                result["filename"] = pdf_file.name
                results.append(result)
            except Exception as e:
                st.error(f"Error analyzing {pdf_file.name}: {str(e)}")

        progress.empty()
        status.empty()

        if results:
            results.sort(key=lambda x: x.get("score", 0), reverse=True)

            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Candidates", len(results))
            with col2:
                shortlisted = len([r for r in results if r.get("recommendation") == "Shortlist"])
                st.metric("Shortlisted", shortlisted)
            with col3:
                avg_score = sum(r.get("score", 0) for r in results) / len(results)
                st.metric("Average Score", f"{avg_score:.0f}/100")
            with col4:
                top_score = max(r.get("score", 0) for r in results)
                st.metric("Top Score", f"{top_score}/100")

            st.divider()

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("### 📈 Score Comparison")
                df = pd.DataFrame([{"Candidate": r.get("name", "Unknown"), "Score": r.get("score", 0)} for r in results])
                fig = px.bar(df, x="Candidate", y="Score", color="Score", color_continuous_scale=["#f87171", "#fbbf24", "#34d399"], template="plotly_dark")
                fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                st.markdown("### 🏆 Rankings")
                for i, r in enumerate(results):
                    score = r.get("score", 0)
                    emoji = "🥇" if score >= 80 else "🥈" if score >= 60 else "🥉"
                    st.info(f"{emoji} #{i+1} {r.get('name', 'Unknown')} - {score}/100 - {r.get('recommendation', 'N/A')}")

            st.divider()
            st.markdown("### 👤 Detailed Profiles")
            for r in results:
                score = r.get("score", 0)
                msg = f"**{r.get('name')}** | Score: {score}/100 | Experience: {r.get('experience')} | Skills: {', '.join(r.get('skills_match', []))} | Missing: {', '.join(r.get('missing_skills', []))} | {r.get('recommendation')}"
                if score >= 80:
                    st.success("🥇 " + msg)
                elif score >= 60:
                    st.info("🥈 " + msg)
                else:
                    st.warning("🥉 " + msg)
else:
    st.info("👆 Enter a job description and upload resumes to get started!")