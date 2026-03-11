import json
import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path

EXPERIMENTS_DIR = Path(__file__).parent.parent / "experiments"
LOG_FILE = EXPERIMENTS_DIR / "guard_logs.json"

def load_logs() -> pd.DataFrame:
    """Reads the JSON log file into a Pandas DataFrame."""
    if not LOG_FILE.exists():
        return pd.DataFrame()
        
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not data:
                return pd.DataFrame()
            return pd.DataFrame(data)
    except Exception:
        return pd.DataFrame()

def render_execution_logs():
    """Renders the data grid showing historical tool invocations."""
    st.header("7. Execution Logs")
    df = load_logs()
    
    if df.empty:
        st.info("No logs found. Run some tool calls to generate data.")
        return
        
    # Sort by timestamp descending
    if "timestamp" in df.columns:
        df = df.sort_values(by="timestamp", ascending=False)
        
    st.dataframe(df, use_container_width=True)
    return df

def generate_visual_analytics(df: pd.DataFrame):
    """Renders visual charts from the historical execution data."""
    if df.empty or "decision" not in df.columns or "risk_score" not in df.columns:
        return
        
    st.header("8. Visual Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Pie chart of Decisions
        decision_counts = df["decision"].value_counts().reset_index()
        decision_counts.columns = ["Decision", "Count"]
        
        color_map = {"ALLOW": "#00CC96", "CONFIRM": "#FFA15A", "BLOCK": "#EF553B"}
        
        fig = px.pie(
            decision_counts, 
            values="Count", 
            names="Decision", 
            title="MCP-GUARD Decisions",
            color="Decision",
            color_discrete_map=color_map
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col2:
        # Histogram of Risk Scores
        fig2 = px.histogram(
            df, 
            x="risk_score", 
            title="Risk Score Distribution",
            nbins=20,
            color="decision",
            color_discrete_map=color_map
        )
        st.plotly_chart(fig2, use_container_width=True)
