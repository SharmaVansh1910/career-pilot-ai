from typing import TypedDict, NotRequired

class InterviewQuestion(TypedDict):
    question: str
    category: str
    tip: str


class CareerState(TypedDict):
    # Input
    resume_text: str        # parsed resume text
    job_description: str    # JD jo user paste kare
    
    # Agent outputs  
    resume_data:  NotRequired[dict]       # structured resume info
    jd_data: NotRequired[dict]          # structured JD info
    match_score: NotRequired[int]        # 0-100 score
    matched_skills: NotRequired[list]    # kaunsi skills match hui
    missing_skills: NotRequired[list]    # kaunsi skills missing hain
    match_summary: NotRequired[str]
    skill_gap_analysis: NotRequired[dict]
    interview_questions: NotRequired[list[InterviewQuestion]]  # list of interview question dicts
    
    # top 10 questions
    cover_letter: NotRequired[str]      # generated cover letter
    
    # Meta
    candidate_name: NotRequired[str] # resume se nikala naam
    job_title: NotRequired[str]         # JD se nikali position
    error: NotRequired[str]              # error message