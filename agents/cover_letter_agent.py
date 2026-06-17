import os
from langchain_google_genai import ChatGoogleGenerativeAI
from core.state import CareerState
from utils.text_cleaner import clean_generated_text

from dotenv import load_dotenv
load_dotenv()

def cover_letter_agent(state: CareerState) -> dict:
    """
    Agent 7 — Cover Letter Generator

    Input:
        state["candidate_name"]
        state["job_title"]
        state["resume_data"]
        state["jd_data"]
        state["matched_skills"]

    Output:
        state["cover_letter"]
    """

    candidate_name = state.get("candidate_name", "Candidate")
    job_title = state.get("job_title", "Target Role")

    resume_data = state.get("resume_data", {})
    jd_data = state.get("jd_data", {})

    matched_skills = state.get("matched_skills", [])

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.5,
    )

    prompt = f"""
You are an expert career coach and professional recruiter.

Write a personalized cover letter for the candidate below.

Candidate Name:
{candidate_name}

Target Role:
{job_title}

Resume Information:
{resume_data}

Job Description Information:
{jd_data}

Matched Skills:
{matched_skills}

Instructions:

1. Write a professional cover letter.
2. Use a formal and confident tone.
3. Mention the candidate's relevant skills.
4. Highlight important projects and achievements from the resume.
5. Connect the candidate's background to the job requirements.
6. Make it personalized and specific.
7. Avoid generic AI-sounding phrases.
8. Keep it to 3–4 paragraphs.
9. End with a professional closing.

Writing Style Requirements:

- Write naturally like a human professional.
- Never use em dashes (—) or en dashes (–).
- Never use bullet symbols such as •, ▪, ✓, →.
- Use normal hyphens (-) only.
- Avoid generic AI phrases.
- Keep the tone professional and natural.


Return only the cover letter text.
"""

    try:
        response = llm.invoke(prompt)

        cover_letter = clean_generated_text(
        response.content
        )
        return {
        "cover_letter": cover_letter
    }

    except Exception as e:
        return {
            "cover_letter": f"Cover letter generation failed: {str(e)}"
        }