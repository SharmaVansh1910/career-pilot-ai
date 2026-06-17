from typing import List
import os

from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI

from core.state import CareerState

from dotenv import load_dotenv
load_dotenv()

class MatchResult(BaseModel):
    match_score: int
    matched_skills: List[str]
    missing_skills: List[str]
    summary: str


def match_agent(state: CareerState) -> dict:
    """
    Agent 4 — Resume vs JD Match Analysis

    Input:
        state["resume_data"]
        state["jd_data"]

    Output:
        match_score
        matched_skills
        missing_skills
    """

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0,
    )

    structured_llm = llm.with_structured_output(MatchResult)

    resume_skills = state.get("resume_data", {}).get("skills", [])
    jd_skills = state.get("jd_data", {}).get("required_skills", [])

    prompt = f"""
You are an expert ATS Resume Evaluator.

Resume Skills:
{resume_skills}

Job Required Skills:
{jd_skills}

Instructions:

1. Compare skills intelligently.
2. Consider equivalent technologies as matches:
   - React.js = ReactJS = React
   - Node.js = NodeJS = Node
   - JS = JavaScript
   - TS = TypeScript
   - PostgreSQL = Postgres
   - GitHub = Git
3. Identify:
   - matched skills
   - missing skills
4. Calculate an ATS-style match score between 0 and 100.
5. Give a short explanation of the score.

Scoring Guidelines:
- 90-100: Excellent fit
- 75-89: Strong fit
- 60-74: Moderate fit
- Below 60: Needs improvement

Return structured output only.
"""

    try:
        result: MatchResult = structured_llm.invoke(prompt)

        return {
            "match_score": result.match_score,
            "matched_skills": result.matched_skills,
            "missing_skills": result.missing_skills,
            "match_summary": result.summary,
        }

    except Exception as e:
        return {
            "match_score": 0,
            "matched_skills": [],
            "missing_skills": [],
            "match_summary": "",
            "error": f"Match Agent failed: {str(e)}",
        }