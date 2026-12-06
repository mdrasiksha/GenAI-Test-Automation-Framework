
import json
from utils.llm_client import ask_ollama


def evaluate_faithfulness(answer, context):

    prompt = f"""
You are an independent GenAI quality evaluator.

Evaluate whether the chatbot answer is supported
by the retrieved context.

Retrieved context:
{context}

Chatbot answer:
{answer}

Return ONLY valid JSON in this format:

{{
    "verdict": "PASS or FAIL",
    "reason": "Brief explanation"
}}

Rules:
- PASS: All factual claims are supported.
- FAIL: Any factual claim is unsupported or contradictory.
"""

    response = ask_ollama(prompt)

    try:
        result = json.loads(response)
    except json.JSONDecodeError:
        raise ValueError("LLM judge returned invalid JSON")

    verdict = result.get("verdict", "").upper()

    if verdict not in ["PASS", "FAIL"]:
        raise ValueError("Invalid judge verdict")

    return result
