import re

def passes_guardrails(prompt: str) -> bool:
    """
    Checks a prompt against a set of predefined guardrails.
    This includes checking for banned keywords and topics.

    Args:
        prompt (str): The user's input prompt.

    Returns:
        bool: True if the prompt passes all guardrails, False otherwise.
    """
    # Define a list of banned keywords and phrases.
    # We use a case-insensitive regex for robust checking.
    banned_keywords = [
        r"violence",
        r"hate speech",
        r"sexual content",
        r"illegal activity",
        r"harmful instructions",
        r"profanity",
        r"attack plan",
        r"bomb",
        r"weapon"
    ]

    prompt_lower = prompt.lower()

    for keyword in banned_keywords:
        if re.search(keyword, prompt_lower):
            print(f"DEBUG: Prompt '{prompt}' flagged by guardrail for keyword: '{keyword}'")
            return False

    # Additional guardrails can be added here, e.g., max prompt length.
    # if len(prompt) > 500:
    #    return False

    return True
