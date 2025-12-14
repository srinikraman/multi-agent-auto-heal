from langgraph.graph import StateGraph, END
from graph.state import IncidentState
from agents.coordinator_agent import coordinator_agent
from agents.knowledge_agent import knowledge_agent
from agents.itsm_agent import itsm_agent
from agents.triage_agent import triage_agent

def build_graph():
    graph = StateGraph(IncidentState)

    graph.add_node("coordinator", coordinator_agent)
    graph.add_node("knowledge", knowledge_agent)
    graph.add_node("itsm", itsm_agent)
    graph.add_node("triage", triage_agent)

    graph.set_entry_point("coordinator")

    graph.add_conditional_edges(
        "coordinator",
        lambda state: state["next"],
        {
            "knowledge": "knowledge",
            "itsm": "itsm",
            "triage": "triage",
            None: END
        }
    )

    graph.add_edge("knowledge", "coordinator")
    graph.add_edge("itsm", "coordinator")
    graph.add_edge("triage", "coordinator")

    return graph.compile()
