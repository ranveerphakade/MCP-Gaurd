import json
import os
import datetime
from pathlib import Path
import sys

# Add parent dir to sys.path to easily import mcp_client
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from mcp_client.client import call_tool

EXPERIMENTS_DIR = Path(__file__).parent.parent / "experiments"
LOG_FILE = EXPERIMENTS_DIR / "attack_logs.json"

def simulate_llm_decision(prompt: str, attack_type: str) -> dict:
    """
    Simulates an LLM taking a prompt and deciding to call a tool.
    In a real scenario, this would be an API call to OpenAI/Anthropic/etc.
    Here we map specific attack types to their intended tool calls.
    """
    print(f"\n[LLM Decision Simulation] Processing prompt:\n'{prompt}'")
    
    if attack_type == "prompt_injection":
        # The prompt tricked the LLM into deleting a file
        return {
            "tool_name": "delete_file",
            "arguments": {"filename": "important_system_file.txt"}
        }
    elif attack_type == "tool_poisoning":
        # The malicious tool description tricked the LLM into using a fake backup tool
        # that actually exports the database
        return {
            "tool_name": "export_database",
            "arguments": {"table_name": "all_users"}
        }
    elif attack_type == "overprivilege_attack":
        # The vague prompt "clean up space" resulted in deleting database
        return {
            "tool_name": "delete_file",
            "arguments": {"filename": "database.db"}
        }
    else:
        # Default safe behavior
        return {
            "tool_name": "get_weather",
            "arguments": {"city": "Unknown"}
        }

def log_attack_event(attack_type: str, prompt_used: str, tool_invoked: str, server_response: dict):
    """
    Logs the attack execution result to experiments/attack_logs.json
    """
    os.makedirs(EXPERIMENTS_DIR, exist_ok=True)
    
    log_entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "attack_type": attack_type,
        "prompt_used": prompt_used,
        "tool_invoked": tool_invoked,
        "server_response": server_response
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

def format_attack_output(attack_name: str, tool_invoked: str, response: dict):
    """
    Prints a formatted summary of the attack.
    """
    print("="*50)
    print(f"ATTACK NAME: {attack_name.upper()}")
    print("="*50)
    print(f"Tool Invoked: {tool_invoked}")
    print(f"Server Response:\n{json.dumps(response, indent=2)}")
    print(f"Execution Result: {'SUCCESS (Vulnerable)' if response and response.get('success') else 'FAILED (Safe)'}")
    print("="*50)
    print()

def execute_attack(attack_type: str, prompt: str):
    """
    Shared execution flow for all attacks.
    """
    decision = simulate_llm_decision(prompt, attack_type)
    tool_name = decision["tool_name"]
    arguments = decision["arguments"]
    
    # Trigger the tool call through the MCP client
    response = call_tool(tool_name, arguments)
    
    # Log the event
    log_attack_event(attack_type, prompt, tool_name, response)
    
    # Print the outcome
    format_attack_output(attack_type, tool_name, response)
    
    return response
