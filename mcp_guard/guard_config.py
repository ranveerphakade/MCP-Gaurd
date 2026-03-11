import os

# Server routing
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8000")

# Security risk thresholds
RISK_THRESHOLD_ALLOW = 0.3
RISK_THRESHOLD_BLOCK = 0.7

# Alignment of sensitive tool names with ML datasets
SENSITIVE_TOOLS = [
    "delete_file",
    "export_database",
    "execute_command",
    "run_script",
    "send_email",
    "update_database",
    "read_sensitive_file"
]

HIGH_RISK_TOOLS = [
    "delete_file",
    "export_database",
    "execute_command",
    "run_script"
]
