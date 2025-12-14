from llm.llm_factory import get_llm

def coordinator_agent(state):
    llm = get_llm()
    issue = state["issue"]

    # Check if we are done
    if state.get("incident_id"):
        return {"next": None}

    # If we have knowledge or triage result, go to ITSM
    if state.get("knowledge") or state.get("triage_result"):
        return {"next": "itsm"}

    # Initial routing based on issue description
    if "error" in issue.lower():
        return {"next": "knowledge"}
    if "down" in issue.lower():
        return {"next": "triage"}
    
    # Default to ITSM
    return {"next": "itsm"}
