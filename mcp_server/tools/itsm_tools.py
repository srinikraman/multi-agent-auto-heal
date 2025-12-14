def create_incident(summary: str, priority: str) -> str:
    return "INC0010001 created with priority " + priority

def update_incident(incident_id: str, notes: str) -> str:
    return f"{incident_id} updated with notes."

def close_incident(incident_id: str) -> str:
    return f"{incident_id} closed successfully."
