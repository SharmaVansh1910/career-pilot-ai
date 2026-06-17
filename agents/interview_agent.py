import os
from typing import List

from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI

from core.state import CareerState
from dotenv import load_dotenv
load_dotenv()

class InterviewQ(BaseModel):
    question: str
    category: str
    tip: str


class InterviewResult(BaseModel):
    questions: List[InterviewQ]


def interview_agent(state: CareerState) -> dict:
    """
    Agent 6 — Interview Preparation Agent

    Input:
        state["jd_data"]
        state["matched_skills"]
        state["missing_skills"]

    Output:
        state["interview_questions"]
    """

    jd_data = state.get("jd_data", {})
    matched_skills = state.get("matched_skills", [])
    missing_skills = state.get("missing_skills", [])
    job_title = state.get("job_title", "Target Role")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.3,
    )

    structured_llm = llm.with_structured_output(InterviewResult)

    prompt = f"""
You are a senior technical interviewer.

Target Role:
{job_title}

Job Description Data:
{jd_data}

Candidate Matched Skills:
{matched_skills}

Candidate Missing Skills:
{missing_skills}

Generate 8-10 realistic interview questions.

Requirements:

1. Include a mix of:
   - Technical questions
   - Behavioral questions
   - Project-based questions

2. Focus heavily on:
   - Required skills from the JD
   - Skills missing from the candidate profile
   - Real-world problem solving

3. For every question provide:
   - question
   - category
   - answering tip

Allowed categories:
- Technical
- Behavioral
- Project-based

Keep tips short and actionable.
"""

    try:
        result: InterviewResult = structured_llm.invoke(prompt)

        return {
            "interview_questions": [
                q.model_dump()
                for q in result.questions
            ]
        }

    except Exception:
        return {
            "interview_questions": []
        }