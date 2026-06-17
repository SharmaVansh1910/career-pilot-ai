import os
from typing import List

from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI

from core.state import CareerState

from dotenv import load_dotenv
load_dotenv()

class SkillRecommendation(BaseModel):
    skill: str
    why_important: str
    how_to_learn: str
    estimated_time: str


class SkillGapResult(BaseModel):
    recommendations: List[SkillRecommendation]
    priority_order: List[str]


def skill_gap_agent(state: CareerState) -> dict:
    """
    Agent 5 — Skill Gap Analyzer

    Input:
        state["missing_skills"]
        state["job_title"]

    Output:
        state["skill_gap_analysis"]
    """

    missing_skills = state.get("missing_skills", [])
    job_title = state.get("job_title", "Target Role")

    if not missing_skills:
        return {
            "skill_gap_analysis": {
                "recommendations": [],
                "priority_order": []
            }
        }

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0,
    )

    structured_llm = llm.with_structured_output(SkillGapResult)

    prompt = f"""
You are a senior career coach.

Target Role:
{job_title}

Missing Skills:
{missing_skills}

For each missing skill provide:

1. Why it is important for this role
2. How to learn it
   (course, documentation, project, certification, etc.)
3. Approximate learning time

Also provide a priority order showing which skills
should be learned first for maximum employability.

Keep explanations concise and practical.
"""

    try:
        result: SkillGapResult = structured_llm.invoke(prompt)

        return {
            "skill_gap_analysis": result.model_dump()
        }

    except Exception:
        return {
            "skill_gap_analysis": {
                "recommendations": [],
                "priority_order": []
            }
        }