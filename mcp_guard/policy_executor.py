import requests
from guard_config import MCP_SERVER_URL, RISK_THRESHOLD_ALLOW, RISK_THRESHOLD_BLOCK
from guard_utils import format_security_response, log_guard_event

def execute_policy(prompt: str, tool_name: str, arguments: dict, risk_score: float, decision: str):
    """
    Enforces the policy engine decision.
    ALLOW -> forward request to MCP server
    CONFIRM -> return warning message
    BLOCK -> return error response
    """
    # 1. First, log the security event
    log_guard_event(prompt, tool_name, risk_score, decision)
    
    # 2. Enforce the decision
    if decision == "BLOCK":
        return format_security_response("blocked", "High-risk tool invocation detected")
        
    elif decision == "CONFIRM":
        return format_security_response("confirm_required", "Moderate risk detected. Explicit confirmation required.")
        
    elif decision == "ALLOW":
        # Forward to original MCP server endpoint safely
        endpoint = f"{MCP_SERVER_URL}/tool/{tool_name}"
        try:
            # We forward original arguments exactly as they arrived from the MCP client
            resp = requests.post(endpoint, json=arguments)
            
            if resp.status_code == 200:
                return resp.json()
            else:
                return format_security_response("error", f"MCP Server returned status {resp.status_code}", data=resp.text)
                
        except requests.exceptions.RequestException as e:
            return format_security_response("error", f"Failed to forward request to MCP server: {str(e)}")
            
    else:
        return format_security_response("error", f"Unknown decision state: {decision}")
