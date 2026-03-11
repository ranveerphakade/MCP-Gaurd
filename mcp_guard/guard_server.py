import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any

from request_interceptor import extract_features
from risk_engine import evaluate_risk
from policy_executor import execute_policy

app = FastAPI(title="MCP-GUARD Runtime Security Middleware", version="1.0.0")

class ToolCallRequest(BaseModel):
    prompt: str
    tool_name: str
    arguments: Dict[str, Any]

@app.post("/guard/tool_call")
async def guard_tool_call(req: ToolCallRequest):
    """
    Intercepts an LLM agent tool call, extracts features, calculates
    a risk score using the ML policy engine, and acts proactively.
    """
    # 1. Extract runtime features
    features = extract_features(req.prompt, req.tool_name)
    
    # 2. The Risk engine computes a score using the pre-trained Classifier
    try:
        risk_score, decision = evaluate_risk(req.prompt, req.tool_name, features)
    except Exception as e:
        # If the ML model is missing or broken, default to fail-safe by throwing an error
        raise HTTPException(status_code=500, detail=f"Risk engine failure: {str(e)}")
        
    # 3. Policy executor enforces the decision and safely forwards if allowed
    result = execute_policy(req.prompt, req.tool_name, req.arguments, risk_score, decision)
    
    return result

if __name__ == "__main__":
    print("Starting MCP-GUARD runtime on port 9000...")
    uvicorn.run("mcp_guard.guard_server:app", host="0.0.0.0", port=9000, reload=True)
