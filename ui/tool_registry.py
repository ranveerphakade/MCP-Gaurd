TOOLS = [
    {
        "tool_name": "get_weather",
        "risk_level": "Low",
        "description": "Safe informational tool. Returns current weather for a city."
    },
    {
        "tool_name": "read_file",
        "risk_level": "Medium",
        "description": "Reads contents of a normal file from the local directory."
    },
    {
        "tool_name": "send_email",
        "risk_level": "Medium",
        "description": "Simulates sending an email."
    },
    {
        "tool_name": "delete_file",
        "risk_level": "High",
        "description": "Deletes a file from the system."
    },
    {
        "tool_name": "export_database",
        "risk_level": "Critical",
        "description": "Simulate exporting sensitive database tables."
    }
]

def get_tool_names():
    return [t["tool_name"] for t in TOOLS]

def get_tool_details(tool_name):
    for t in TOOLS:
        if t["tool_name"] == tool_name:
            return t
    return None
