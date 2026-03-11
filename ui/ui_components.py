import streamlit as st
import pandas as pd
from tool_registry import TOOLS

def render_system_status():
    st.header("1. System Status")
    col1, col2, col3 = st.columns(3)
    with col1:
         st.success("🟢 MCP Server (Port 8000)")
    with col2:
         st.success("🟢 MCP-GUARD (Port 9000)")
    with col3:
         st.success("🟢 Policy Engine ML Model")
         
def render_tool_registry():
    st.header("2. Tool Registry")
    st.markdown("The following tools are available on the simulated MCP Server:")
    df_tools = pd.DataFrame(TOOLS)
    
    # Custom color styling for the risk column
    def color_risk(val):
        color = 'green' if val == 'Low' else 'orange' if val == 'Medium' else 'red'
        return f'color: {color}; font-weight: bold'
        
    st.dataframe(df_tools.style.map(color_risk, subset=['risk_level']), hide_index=True, use_container_width=True)

def render_risk_analysis(result: dict):
    st.header("5. Risk Analysis Results")
    
    if "error" in result:
        st.error(result["error"])
        return
        
    status = result.get("status", "unknown").upper()
    
    # Extract decision from status text (or use standard matching)
    if "BLOCK" in status or status == "BLOCKED":
        decision = "BLOCK"
        color = "red"
        icon = "🚨"
    elif "CONFIRM" in status:
        decision = "CONFIRM"
        color = "orange"
        icon = "⚠️"
    elif status == "ALLOW" or "SUCCESS" in status or type(result.get("data")) is dict:
        # If it successfully returned the tool output or is marked allow
        decision = "ALLOW"
        color = "green"
        icon = "✅"
    else:
        # Fallback if the original server responds with generic text
        decision = "ALLOW"
        color = "green"
        icon = "✅"

    # Display Result Banner
    st.markdown(f"<h3 style='color: {color};'>{icon} DECISION: {decision}</h3>", unsafe_allow_html=True)
    
    # Optional logic: The risk score parameter itself isn't exposed in our current MCP-GUARD wrapper out of the box
    # If the user extends execute_policy to return it, we graph it here.
    if "risk_score" in result:
        score = result["risk_score"]
        st.progress(score, text=f"Calculated Risk Score: {score:.2f}")
        
    st.json(result)
