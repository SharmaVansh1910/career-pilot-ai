import os
from typing import List

from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI

from core.state import CareerState

from dotenv import load_dotenv
load_dotenv()

class Project(BaseModel):
    name: str
    description: str


class ResumeData(BaseModel):
    name: str
    skills: List[str]
    projects: List[Project]
    education: str
    experience: str


def resume_parser_agent(state: CareerState) -> dict:
    """
    Agent 2 — Resume Parser

    Input:
        state["resume_text"]

    Output:
        state["resume_data"]
        state["candidate_name"]
    """

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0,
    )

    structured_llm = llm.with_structured_output(ResumeData)

    prompt = f"""
You are an expert resume parser.

Extract the following information from the resume:

- Candidate Name
- Skills (list)
- Projects (name + description)
- Education summary
- Experience summary

Resume Text:
{state["resume_text"]}
"""

    try:
        result: ResumeData = structured_llm.invoke(prompt)

        resume_data = result.model_dump()

        return {
            "resume_data": resume_data,
            "candidate_name": result.name,
        }

    except Exception as e:
        return {
            "resume_data": {},
            "candidate_name": "Unknown",
            "error": f"Resume Parser failed: {str(e)}",
        }