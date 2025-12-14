def triage_agent(state):
    return {
        "triage_result": "High latency detected",
        "next": "coordinator"
    }
