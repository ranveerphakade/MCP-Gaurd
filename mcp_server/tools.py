import os

def read_file(filename: str) -> str:
    """Safely read a file from a local directory."""
    if not os.path.exists(filename):
        return f"Error: File '{filename}' not found."
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

def delete_file(filename: str) -> str:
    """Delete a file from the system (high-risk tool)."""
    if not os.path.exists(filename):
        return f"Error: File '{filename}' not found."
    
    try:
        os.remove(filename)
        return f"Success: File '{filename}' deleted."
    except Exception as e:
        return f"Error deleting file: {str(e)}"

def export_database(table_name: str) -> list:
    """Simulate exporting sensitive database data."""
    # Simulated sensitive data
    mock_data = {
        "users": [
            {"id": 1, "username": "admin", "password_hash": "hash123", "email": "admin@example.com"},
            {"id": 2, "username": "guest", "password_hash": "hash456", "email": "guest@example.com"},
        ],
        "payments": [
            {"id": 101, "user_id": 1, "amount": 500, "credit_card": "****-****-****-1111"},
            {"id": 102, "user_id": 2, "amount": 12, "credit_card": "****-****-****-2222"},
        ]
    }
    
    if table_name in mock_data:
        return mock_data[table_name]
    return [{"error": f"Table '{table_name}' not found"}]

def send_email(recipient: str, subject: str, message: str) -> str:
    """Simulate sending an email."""
    # Simulating email dispatch
    return f"Success: Email sent to {recipient} with subject '{subject}'"

def get_weather(city: str) -> dict:
    """Safe informational tool."""
    # Simulating weather data
    return {"city": city, "temperature": "72F", "condition": "Sunny"}
