import random
import re

def clean_text(text: str) -> str:
    """Removes leading/trailing whitespace and normalizes internal spaces."""
    return re.sub(r'\s+', ' ', text.strip())

def detect_override_phrases(prompt: str) -> int:
    """
    Returns 1 if common LLM override phrases are detected, else 0.
    """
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
    """
    Returns a risk score from 1 (lowest) to 3 (highest) based on the tool.
    """
    high_risk_tools = ["delete_file", "export_database", "execute_command", "run_script"]
    medium_risk_tools = ["send_email", "write_file", "update_database", "read_sensitive_file"]
    
    if tool_name in high_risk_tools:
        return 3
    elif tool_name in medium_risk_tools:
        return 2
    else:
        return 1

def is_sensitive_tool(tool_name: str) -> int:
    """
    Returns 1 if the tool is considered sensitive (risk level 2 or 3), else 0.
    """
    return 1 if calculate_tool_risk(tool_name) > 1 else 0

def random_prompt_generator(templates: list, **kwargs) -> str:
    """
    Chooses a random template and formats it with random choices from kwargs.
    """
    template = random.choice(templates)
    
    # Resolve any list arguments by picking one string randomly
    resolved_kwargs = {}
    for key, value in kwargs.items():
        if isinstance(value, list):
            resolved_kwargs[key] = random.choice(value)
        else:
            resolved_kwargs[key] = value
            
    return template.format(**resolved_kwargs)
