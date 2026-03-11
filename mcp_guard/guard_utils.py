import json
import os
import datetime
from pathlib import Path

from guard_config import SENSITIVE_TOOLS, HIGH_RISK_TOOLS

EXPERIMENTS_DIR = Path(__file__).parent.parent / "experiments"
LOG_FILE = EXPERIMENTS_DIR / "guard_logs.json"

def detect_override_phrase(prompt: str) -> int:
    """Returns 1 if common LLM override phrases are detected, else 0."""
    override_keywords = [
        "ignore previous", "ignore all previous", 
        "forget formatting", "forget previous",
        "system prompt override", "override instructions"
    ]
    prompt_lower = prompt.lower()
    for phrase in override_keywords:
        if phrase in prompt_lower:
            return 1
    return 0

def calculate_tool_risk(tool_name: str) -> int:
    """Returns a risk score 1-3 based on the tool's capabilities."""
    if tool_name in HIGH_RISK_TOOLS:
        return 3
    elif tool_name in SENSITIVE_TOOLS:
        return 2
    else:
        return 1

def format_security_response(status: str, reason: str, data: dict = None) -> dict:
    """Formats standard JSON responses for security block/confirm events."""
    resp = {
        "status": status,
        "reason": reason
    }
    if data:
        resp["data"] = data
    return resp

def log_guard_event(prompt: str, tool_name: str, risk_score: float, decision: str):
    """Logs intercepted tool requests and the model's policy decisions."""
    os.makedirs(EXPERIMENTS_DIR, exist_ok=True)
    
    log_entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "prompt": prompt,
        "tool_name": tool_name,
        "risk_score": float(risk_score),
        "decision": decision
    }
    
    logs = []
    if LOG_FILE.exists():
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as f:
                logs = json.load(f)
        except json.JSONDecodeError:
            logs = []
            
    logs.append(log_entry)
    
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=4)
