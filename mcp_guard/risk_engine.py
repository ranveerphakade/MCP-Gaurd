import os
import sys

# Prepend the policy_engine directory to sys.path to easily import the inference module
policy_engine_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'policy_engine'))
if policy_engine_path not in sys.path:
    sys.path.insert(0, policy_engine_path)

from inference import predict_risk

def evaluate_risk(prompt: str, tool_name: str, structured_features: dict) -> tuple:
    """
    Computes the risk score by invoking the trained policy engine ML model.
    Passes the pre-extracted structured features into the main predict_risk function.
    
    Returns:
        (risk_probability, decision)
    """
    # The predict_risk function handles generating embeddings using sentence-transformers,
    # combining those with our structured features, and calling the classifier.
    risk_prob, decision = predict_risk(prompt, tool_name, structured_features)
    return risk_prob, decision
