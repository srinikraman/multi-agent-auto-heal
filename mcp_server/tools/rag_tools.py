def search_application_docs(app_name: str, issue: str) -> str:
    return f"[RAG] Found documentation for {app_name} related to '{issue}'."

def get_sop(app_name: str) -> str:
    return f"[RAG] SOP for {app_name}: Restart service and verify logs."