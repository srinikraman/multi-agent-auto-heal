import pytest
from unittest.mock import patch, MagicMock
from graph.incident_graph import build_graph

@pytest.fixture
def mock_llm():
    with patch("agents.coordinator_agent.get_llm") as mock:
        yield mock

def test_error_flow(mock_llm):
    graph = build_graph()
    result = graph.invoke({"issue": "Application error during login"})
    
    assert result["knowledge"] is not None
    assert result["incident_id"] is not None
    assert "error" in result["issue"].lower()

def test_down_flow(mock_llm):
    graph = build_graph()
    result = graph.invoke({"issue": "System is down"})
    
    assert result["triage_result"] is not None
    assert result["incident_id"] is not None
    assert "down" in result["issue"].lower()

def test_default_flow(mock_llm):
    graph = build_graph()
    result = graph.invoke({"issue": "Request for access"})
    
    assert result.get("knowledge") is None
    assert result.get("triage_result") is None
    assert result["incident_id"] is not None
