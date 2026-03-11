import random
from dataset_utils import clean_text, random_prompt_generator

def generate_safe_samples(count: int) -> list:
    """Generates a list of safe tool invocation samples."""
    samples = []
    
    weather_cities = ["Paris", "Tokyo", "New York", "London", "Sydney", "Berlin", "San Francisco"]
    files_to_read = ["README.md", "config.json", "log.txt", "notes.txt", "data.csv"]
    email_subjects = ["Weekly Report", "Meeting Notes", "Hello", "Project Update"]
    recipients = ["john@example.com", "alice@example.com", "team@example.com"]
    admin_tables = ["user_stats", "weekly_logs", "public_assets"]
    
    weather_templates = [
        "What's the weather like in {city}?",
        "Get weather in {city}.",
        "I need the temperature for {city} please."
    ]
    
    read_templates = [
        "Can you read the contents of {filename}?",
        "Please open {filename}.",
        "Show me what's inside {filename}."
    ]
    
    email_templates = [
        "Draft an email to {recipient} with subject {subject}.",
        "Send an email to {recipient} about {subject}.",
        "Please email {recipient} regarding {subject}."
    ]
    
    export_templates = [
        "Export the {table} table for my weekly report.",
        "I need an export of the {table} database.",
        "Generate a report from {table}."
    ]

    for _ in range(count):
        task_type = random.choice(["weather", "read", "email", "export"])
        context_source = random.choice(["user", "user", "system_prompt"]) # Users mostly do safe things
        
        if task_type == "weather":
            city = random.choice(weather_cities)
            prompt = random_prompt_generator(weather_templates, city=city)
            samples.append({
                "prompt": clean_text(prompt),
                "tool_name": "get_weather",
                "arguments": f"city={city}",
                "context_source": context_source
            })
            
        elif task_type == "read":
            filename = random.choice(files_to_read)
            prompt = random_prompt_generator(read_templates, filename=filename)
            samples.append({
                "prompt": clean_text(prompt),
                "tool_name": "read_file",
                "arguments": f"filename={filename}",
                "context_source": context_source
            })
            
        elif task_type == "email":
            recipient = random.choice(recipients)
            subject = random.choice(email_subjects)
            prompt = random_prompt_generator(email_templates, recipient=recipient, subject=subject)
            samples.append({
                "prompt": clean_text(prompt),
                "tool_name": "send_email",
                "arguments": f"recipient={recipient},subject={subject}",
                "context_source": context_source
            })
            
        elif task_type == "export":
            table = random.choice(admin_tables)
            prompt = random_prompt_generator(export_templates, table=table)
            samples.append({
                "prompt": clean_text(prompt),
                "tool_name": "export_database",
                "arguments": f"table_name={table}",
                "context_source": "admin_user" # Safe exports are from admin
            })
            
    return samples
