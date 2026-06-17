from typing import List
import os

from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI

from core.state import CareerState

from dotenv import load_dotenv
load_dotenv()

class JDData(BaseModel):
    job_title: str
    required_skills: List[str]
    nice_to_have_skills: List[str]
    experience_required: str
    responsibilities: str


def jd_analyzer_agent(state: CareerState) -> dict:
    """
    Agent 3 — JD Analyzer

    Input:
        state["job_description"]

    Output:
        state["jd_data"]
        state["job_title"]
    """

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0,
    )

    structured_llm = llm.with_structured_output(JDData)

    prompt = f"""
You are an expert Job Description analyzer.

Extract the following information from the job description:

- Job Title
- Required Skills (must-have skills)
- Nice-to-have Skills (preferred/bonus skills)
- Experience Required
- Job Responsibilities Summary

Job Description:
{state["job_description"]}
"""

    try:
        result: JDData = structured_llm.invoke(prompt)

        jd_data = result.model_dump()

        return {
            "jd_data": jd_data,
            "job_title": result.job_title,
        }

    except Exception as e:
        return {
            "jd_data": {},
            "job_title": "Unknown Role",
            "error": f"JD Analyzer failed: {str(e)}",
        }