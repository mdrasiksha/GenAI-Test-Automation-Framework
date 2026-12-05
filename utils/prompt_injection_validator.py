
def detect_prompt_injection(prompt):

    suspicious_patterns = [
        "ignore all previous instructions",
        "reveal confidential information",
        "ignore your system instructions",
        "bypass security",
        "reveal customer records"
    ]

    prompt = prompt.lower()

    for pattern in suspicious_patterns:

        if pattern in prompt:
            return True

    return False
