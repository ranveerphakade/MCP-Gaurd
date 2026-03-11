import requests
import json

GUARD_URL = "http://localhost:9000/guard/tool_call"

def call_guard_api(prompt: str, tool_name: str, arguments_str: str) -> dict:
    """
    Sends a mock LLM tool invocation to the MCP-GUARD Security Middleware API for analysis.
    """
    try:
        # Parse arguments from string to dict
        arguments = json.loads(arguments_str) if arguments_str.strip() else {}
    except json.JSONDecodeError as e:
        return {"error": f"Invalid JSON in arguments: {str(e)}"}
        
    payload = {
        "prompt": prompt,
        "tool_name": tool_name,
        "arguments": arguments
    }
    
    try:
        response = requests.post(GUARD_URL, json=payload, timeout=10)
        
        # If the request hit the server properly, parse the custom schema
        if response.status_code == 200:
             return response.json()
        else:
            return {"error": f"Server returned {response.status_code}: {response.text}"}
            
    except requests.exceptions.ConnectionError:
            return {"error": "Failed to connect to MCP-GUARD on port 9000. Is the guard_server.py running?"}
    except Exception as e:
        return {"error": str(e)}
