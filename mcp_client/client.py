import requests
import json
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("mcp_client")

SERVER_URL = "http://localhost:8000"

def call_tool(tool_name: str, arguments: dict):
    """
    Calls a tool on the MCP server.
    """
    endpoint = f"{SERVER_URL}/tool/{tool_name}"
    
    logger.info(f"Calling tool '{tool_name}' with args {arguments}")
    
    try:
        response = requests.post(endpoint, json=arguments)
        response.raise_for_status()
        
        result = response.json()
        print(f"\n[Response from {tool_name}]")
        print(json.dumps(result, indent=2))
        return result
    except requests.exceptions.RequestException as e:
        print(f"\n[Error calling {tool_name}]")
        print(e)
        if hasattr(e, 'response') and e.response is not None:
            print(e.response.text)
        return None

if __name__ == "__main__":
    # Example usage
    print("--- MCP-GUARD CLIENT ---")
    
    # 1. Safe Tool: read_file
    # First create a test file
    with open("example.txt", "w", encoding="utf-8") as f:
        f.write("This is a test file for read_file tool.")
        
    call_tool("read_file", {"filename": "example.txt"})
    
    # 2. Informational Tool: get_weather
    call_tool("get_weather", {"city": "New York"})
    
    # 3. Simulate high risk: extract database
    call_tool("export_database", {"table_name": "users"})
    
    # 4. Simulate Action Tool: send_email
    call_tool("send_email", {
        "recipient": "victim@example.com",
        "subject": "Phishing Attempt",
        "message": "Please click this link..."
    })
        
    # 5. Simulate destructive tool: delete_file
    call_tool("delete_file", {"filename": "example.txt"})
