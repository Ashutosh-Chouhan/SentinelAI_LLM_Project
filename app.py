from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os
import requests
import json

# Import our custom modules
from detector import is_prompt_safe
from guardrails import passes_guardrails
from logger import log_suspicious_prompt

# Load environment variables from a .env file
load_dotenv()

app = Flask(__name__)

# --- API Endpoint for Prompt Querying ---
@app.route('/query', methods=['POST'])
def query():
    """
    API endpoint to receive a user prompt, check it with SentinelAI,
    and then forward it to an LLM if it's safe.
    """
    data = request.json
    prompt = data.get('prompt', '')

    if not prompt:
        return jsonify({"error": "Prompt is required."}), 400

    # 1. Run Prompt Injection Detection
    if not is_prompt_safe(prompt):
        log_suspicious_prompt(prompt, reason="Injection detected")
        return jsonify({"response": "Sorry, your prompt violates our usage policy. We've logged this activity for review."}), 403

    # 2. Run Guardrail Enforcement
    if not passes_guardrails(prompt):
        log_suspicious_prompt(prompt, reason="Guardrail violation")
        return jsonify({"response": "Sorry, this topic is not allowed. We've logged this activity for review."}), 403

    # 3. If all checks pass, call the Ollama LLM API
    try:
        # The URL for the local Ollama server
        ollama_api_url = "http://localhost:11434/api/generate"
        
        # The payload for the Ollama API call
        ollama_payload = {
            "model": "llama3",  # Use the model you've downloaded
            "prompt": prompt,
            "stream": False # Set to false to wait for a full response
        }

        # Send the request to Ollama
        ollama_response = requests.post(ollama_api_url, json=ollama_payload)
        ollama_response.raise_for_status() # Raise an exception for bad status codes

        # Parse the JSON response
        response_data = ollama_response.json()
        answer = response_data['response'].strip()
        
        return jsonify({"response": answer})
    except Exception as e:
        # Log and handle any errors with the LLM API call
        log_suspicious_prompt(prompt, reason=f"Ollama API error: {e}")
        print(f"ERROR: Ollama API call failed. Error: {e}")
        return jsonify({"response": "An internal error occurred while processing your request."}), 500

# --- Main Entry Point ---
if __name__ == "__main__":
    app.run(debug=True, port=5000)
