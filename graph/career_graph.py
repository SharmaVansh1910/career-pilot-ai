from langgraph.graph import StateGraph, START, END

from core.state import CareerState

from agents.resume_parser import resume_parser_agent
from agents.jd_analyzer import jd_analyzer_agent
from agents.match_agent import match_agent
from agents.skill_gap_agent import skill_gap_agent
from agents.interview_agent import interview_agent
from agents.cover_letter_agent import cover_letter_agent


def build_graph():
    """
    Career Pilot AI Workflow

    START
      ↓
    resume_parser
      ↓
    jd_analyzer
      ↓
    match_agent
      ↓
    skill_gap_agent
      ↓
    interview_agent
      ↓
    cover_letter_agent
      ↓
    END
    """

    graph = StateGraph(CareerState)

    # Nodes
    graph.add_node("resume_parser", resume_parser_agent)
    graph.add_node("jd_analyzer", jd_analyzer_agent)
    graph.add_node("match_agent", match_agent)
    graph.add_node("skill_gap_agent", skill_gap_agent)
    graph.add_node("interview_agent", interview_agent)
    graph.add_node("cover_letter_agent", cover_letter_agent)

    # Flow
    graph.add_edge(START, "resume_parser")

    graph.add_edge("resume_parser", "jd_analyzer")
    graph.add_edge("jd_analyzer", "match_agent")
    graph.add_edge("match_agent", "skill_gap_agent")
    graph.add_edge("skill_gap_agent", "interview_agent")
    graph.add_edge("interview_agent", "cover_letter_agent")

    graph.add_edge("cover_letter_agent", END)

    return graph.compile()