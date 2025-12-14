def check_app_health(app_name: str) -> str:
    return f"{app_name} is UP but latency is high."

def get_recent_logs(app_name: str) -> str:
    return f"Recent logs for {app_name}: timeout errors observed."