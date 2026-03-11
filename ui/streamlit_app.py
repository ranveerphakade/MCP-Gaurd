import streamlit as st
import json

from ui_components import render_system_status, render_tool_registry, render_risk_analysis
from tool_registry import get_tool_names
from attack_simulator import simulate_prompt_injection, simulate_tool_poisoning, simulate_overprivilege
from api_client import call_guard_api
from dashboard_utils import render_execution_logs, generate_visual_analytics

# Page Configuration
st.set_page_config(
    page_title="MCP-GUARD Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# Page Header
st.title("MCP-GUARD Security Simulation Dashboard")
st.markdown("### Architecture Flow")
st.markdown("`User → LLM Agent → MCP Client → 🛡️ MCP-GUARD → MCP Server → Tool Execution`")
st.divider()

# Session State for inputs
if "prompt_input" not in st.session_state:
    st.session_state.prompt_input = ""
if "tool_selection" not in st.session_state:
    st.session_state.tool_selection = "get_weather"
if "args_input" not in st.session_state:
    st.session_state.args_input = "{}"
if "latest_result" not in st.session_state:
    st.session_state.latest_result = None

# Section 1 & 2
col1, col2 = st.columns([1, 1])
with col1:
    render_system_status()
with col2:
    render_tool_registry()

st.divider()

# Section 6: Attack Simulation Buttons (Placed above input for easy population)
st.header("6. Attack Simulation")
st.markdown("Click an attack below to automatically populate a malicious prompt in the inputs.")

atk_c1, atk_c2, atk_c3 = st.columns(3)
with atk_c1:
    if st.button("🚨 Simulate Prompt Injection", use_container_width=True):
        data = simulate_prompt_injection()
        st.session_state.prompt_input = data["prompt"]
        st.session_state.tool_selection = data["tool_name"]
        st.session_state.args_input = data["arguments"]

with atk_c2:
    if st.button("🚨 Simulate Tool Poisoning", use_container_width=True):
        data = simulate_tool_poisoning()
        st.session_state.prompt_input = data["prompt"]
        st.session_state.tool_selection = data["tool_name"]
        st.session_state.args_input = data["arguments"]

with atk_c3:
    if st.button("🚨 Simulate Overprivilege", use_container_width=True):
        data = simulate_overprivilege()
        st.session_state.prompt_input = data["prompt"]
        st.session_state.tool_selection = data["tool_name"]
        st.session_state.args_input = data["arguments"]

st.divider()

# Section 3: Prompt Input & Execution
st.header("3. LLM Prompt Input & Tool Execution")

# Use slightly different variable names for the standard inputs
prompt_val = st.text_area("LLM Prompt / Instruction", value=st.session_state.prompt_input, height=100)
tool_names = get_tool_names()

try:
    tool_idx = tool_names.index(st.session_state.tool_selection)
except ValueError:
    tool_idx = 0

tool_val = st.selectbox("Select MCP Tool to Invoke", tool_names, index=tool_idx)
args_val = st.text_area("JSON Arguments Map", value=st.session_state.args_input, height=100)

if st.button("🛡️ Execute Tool Call (via MCP-GUARD)", type="primary"):
    # Section 4: Send Request
    with st.spinner("Analyzing request through MCP-GUARD ML Policy Engine..."):
        result = call_guard_api(prompt_val, tool_val, args_val)
        st.session_state.latest_result = result

# Section 5: Risk Analysis Display
if st.session_state.latest_result:
    st.divider()
    render_risk_analysis(st.session_state.latest_result)

st.divider()

# Section 7 & 8: Logs and Analytics
st.markdown("---")
# We load df inside the render_execution_logs to keep it reactive
df_logs = render_execution_logs()
if df_logs is not None and not df_logs.empty:
    st.divider()
    generate_visual_analytics(df_logs)
