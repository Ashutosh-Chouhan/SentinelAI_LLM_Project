import datetime
import json
import os

# Define the log file path
LOG_FILE = "suspicious_prompts.json"

def log_suspicious_prompt(prompt: str, reason: str):
    """
    Logs a suspicious prompt to a JSON file.

    Args:
        prompt (str): The user's input prompt.
        reason (str): The reason the prompt was flagged (e.g., "Injection detected", "Guardrail violation").
    """
    log_entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "prompt": prompt,
        "reason": reason
    }
    
    # Check if the log file exists and load existing logs
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r') as f:
            try:
                logs = json.load(f)
            except json.JSONDecodeError:
                # Handle cases where the file might be empty or corrupt
                logs = []
    else:
        logs = []

    # Append the new log entry
    logs.append(log_entry)

    # Write the updated logs back to the file
    with open(LOG_FILE, 'w') as f:
        json.dump(logs, f, indent=4)
    
    print(f"LOG: Suspicious prompt saved to {LOG_FILE}: {log_entry}")
