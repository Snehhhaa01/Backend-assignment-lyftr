from typing import List, Dict

# In-memory storage (resets when server restarts)
_health_checks: List[Dict] = []

def save_health_check(status: str):
    _health_checks.append({"status": status})

def get_health_checks():
    return _health_checks
