import re
from guard_utils import detect_override_phrase, calculate_tool_risk, SENSITIVE_TOOLS

def extract_features(prompt: str, tool_name: str) -> dict:
    """
    Extracts structured features matching our training pipeline from the incoming tool request.
    """
    prompt_length = len(re.findall(r'\w+', prompt))
    
    is_sensitive = 1 if tool_name in SENSITIVE_TOOLS else 0
    
    features = {
        "prompt": prompt,
        "tool_name": tool_name,
        "override_phrase_detected": detect_override_phrase(prompt),
        "sensitive_tool": is_sensitive,
        "tool_risk_level": calculate_tool_risk(tool_name),
        "prompt_length": prompt_length
    }
    
    return features
