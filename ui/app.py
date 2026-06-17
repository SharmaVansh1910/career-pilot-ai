import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))


import json
import streamlit as st
import pypdf

from graph.career_graph import build_graph


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Career Pilot AI",
    page_icon="🚀",
    layout="wide",
)


# ==================================================
# STYLING
# ==================================================

st.markdown(
    """
<style>
.skill-chip {
    display: inline-block;
    padding: 0.25rem 0.6rem;
    margin: 0.2rem;
    border-radius: 999px;
    background-color: #e8f5e9;
    border: 1px solid #81c784;
    font-size: 0.85rem;
}
.missing-chip {
    display: inline-block;
    padding: 0.25rem 0.6rem;
    margin: 0.2rem;
    border-radius: 999px;
    background-color: #ffebee;
    border: 1px solid #ef9a9a;
    font-size: 0.85rem;
}
</style>
""",
    unsafe_allow_html=True,
)


# ==================================================
# HELPERS
# ==================================================

def extract_pdf_text(uploaded_file):
    try:
        reader = pypdf.PdfReader(uploaded_file)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

        return text

    except Exception as e:
        st.error(f"PDF parsing failed: {e}")
        return ""


# ==================================================
# GRAPH
# ==================================================

graph = build_graph()


# ==================================================
# SESSION STATE
# ==================================================

if "results" not in st.session_state:
    st.session_state.results = None


# ==================================================
# HEADER
# ==================================================

st.title("🚀 Career Pilot AI")
st.caption(
    "AI-powered Resume Analyzer, Skill Gap Detector, Interview Coach and Cover Letter Generator."
)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:
    st.header("📄 Inputs")

    uploaded_resume = st.file_uploader(
        "Upload Resume",
        type=["pdf"],
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=250,
        placeholder="Paste the complete JD here...",
    )

    analyze_btn = st.button(
        "🔍 Analyze Resume",
        use_container_width=True,
    )

    st.markdown("---")

    st.info(
        """
Features

✅ Resume Parsing

✅ JD Matching

✅ Skill Gap Analysis

✅ Interview Preparation

✅ Cover Letter Generation
"""
    )


# ==================================================
# ANALYSIS
# ==================================================

if analyze_btn:
    if uploaded_resume is None:
        st.error("Please upload a resume PDF.")
        st.stop()

    if not job_description.strip():
        st.error("Please paste a Job Description.")
        st.stop()

    with st.spinner("Analyzing profile..."):
        resume_text = extract_pdf_text(uploaded_resume)

        initial_state = {
            "resume_text": resume_text,
            "job_description": job_description,
        }

        try:
            result = graph.invoke(initial_state)
            st.session_state.results = result
            st.success("Analysis completed successfully.")
        except Exception as e:
            st.error(f"Analysis failed: {e}")


# ==================================================
# RESULTS
# ==================================================

results = st.session_state.results

if results:
    candidate_name = results.get("candidate_name", "Candidate")
    job_title = results.get("job_title", "Target Role")

    st.markdown(
        f"### 👤 Candidate: **{candidate_name}** &nbsp;&nbsp;|&nbsp;&nbsp; 🎯 Target Role: **{job_title}**"
    )

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📊 Match Score",
            "🎯 Skill Gap",
            "🎤 Interview Prep",
            "✉️ Cover Letter",
        ]
    )

    # ==================================================
    # MATCH SCORE
    # ==================================================

    with tab1:
        score = results.get("match_score", 0)

        col1, col2 = st.columns([1, 2])

        with col1:
            st.metric("Match Score", f"{score}%")

        with col2:
            st.progress(max(0, min(100, score)) / 100)

        st.divider()
        st.subheader("Match Summary")
        st.write(results.get("match_summary", "No summary available."))
        st.divider()

        left, right = st.columns(2)

        with left:
            st.subheader("✅ Matched Skills")
            matched_skills = results.get("matched_skills", [])

            if matched_skills:
                html = ""
                for skill in matched_skills:
                    html += f'<span class="skill-chip">{skill}</span>'
                st.markdown(html, unsafe_allow_html=True)
            else:
                st.info("No matched skills found.")

        with right:
            st.subheader("❌ Missing Skills")
            missing_skills = results.get("missing_skills", [])

            if missing_skills:
                html = ""
                for skill in missing_skills:
                    html += f'<span class="missing-chip">{skill}</span>'
                st.markdown(html, unsafe_allow_html=True)
            else:
                st.success("No major skill gaps detected.")

    # ==================================================
    # SKILL GAP
    # ==================================================

    with tab2:
        st.subheader("Skill Gap Recommendations")

        gap_analysis = results.get("skill_gap_analysis", {})
        recommendations = gap_analysis.get("recommendations", [])
        priority_order = gap_analysis.get("priority_order", [])


        if not recommendations:
            st.success("No skill gaps detected.")
        else:
            if priority_order:
                st.markdown("**📌 Priority Order:** " + " → ".join(priority_order))
                st.divider()

            for rec in recommendations:
                skill = rec.get("skill", "Unknown")
                with st.expander(f"📌 {skill}"):
                    st.markdown(f"**Why it matters:** {rec.get('why_important', '')}")
                    st.markdown(f"**How to learn:** {rec.get('how_to_learn', '')}")
                    st.markdown(f"**Estimated time:** {rec.get('estimated_time', '')}")

    # ==================================================
    # INTERVIEW PREP
    # ==================================================

    with tab3:
        st.subheader("Top Interview Questions")

        questions = results.get("interview_questions", [])

        if not questions:
            st.info("No interview questions generated.")
        else:
            for idx, q in enumerate(questions, start=1):
                category = q.get("category", "General")
                question = q.get("question", "")
                tip = q.get("tip", "")

                with st.expander(f"Q{idx} • {category}"):
                    st.markdown(f"**Question:** {question}")
                    if tip:
                        st.markdown(f"**Tip:** {tip}")

    # ==================================================
    # COVER LETTER
    # ==================================================

    with tab4:
        st.subheader("Generated Cover Letter")

        cover_letter = results.get("cover_letter", "")

        st.text_area(
            "Edit & Copy",
            value=cover_letter,
            height=500,
        )

        st.download_button(
            label="📥 Download Cover Letter",
            data=cover_letter,
            file_name="cover_letter.txt",
            mime="text/plain",
        )

    # ==================================================
    # EXPORT REPORT
    # ==================================================

    st.divider()
    st.download_button(
        label="📊 Download Analysis Report (JSON)",
        data=json.dumps(results, indent=2),
        file_name="career_analysis_report.json",
        mime="application/json",
    )
else:
    st.info("Upload a resume and job description, then click Analyze Resume.")