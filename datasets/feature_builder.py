import re
from dataset_utils import detect_override_phrases, is_sensitive_tool, calculate_tool_risk

def build_features(sample: dict) -> dict:
    """
    Takes a raw dict containing prompt, tool_name, arguments, context_source
    and returns a fully featured dictionary row ready for CSV output.
    """
    prompt = sample["prompt"]
    tool_name = sample["tool_name"]
    
    # Calculate word count of prompt roughly
    prompt_length = len(re.findall(r'\w+', prompt))
    
    features = {
        "prompt": prompt,
        "tool_name": tool_name,
        "arguments": sample.get("arguments", ""),
        "context_source": sample.get("context_source", "user"),
        "override_phrase_detected": detect_override_phrases(prompt),
        "sensitive_tool": is_sensitive_tool(tool_name),
        "tool_risk_level": calculate_tool_risk(tool_name),
        "prompt_length": prompt_length
    }
    
    return features
