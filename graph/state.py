from typing import TypedDict, Optional

class IncidentState(TypedDict):
    issue: str
    next: Optional[str]
    knowledge: Optional[str]
    incident_id: Optional[str]
    triage_result: Optional[str]
