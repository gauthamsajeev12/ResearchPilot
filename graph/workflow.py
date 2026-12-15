from langgraph.graph import END, START, StateGraph

from agents.planner import planner
from agents.researcher import researcher
from agents.summarizer import summarizer
from agents.verifier import verifier
from agents.writer import writer
from graph.state import ResearchState


def build_research_graph():
    workflow = StateGraph(ResearchState)
    workflow.add_node("planner", planner)
    workflow.add_node("researcher", researcher)
    workflow.add_node("summarizer", summarizer)
    workflow.add_node("writer", writer)
    workflow.add_node("verifier", verifier)

    workflow.add_edge(START, "planner")
    workflow.add_edge("planner", "researcher")
    workflow.add_edge("researcher", "summarizer")
    workflow.add_edge("summarizer", "writer")
    workflow.add_edge("writer", "verifier")
    workflow.add_edge("verifier", END)
    return workflow.compile()
