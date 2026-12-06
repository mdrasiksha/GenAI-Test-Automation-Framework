
from utils.llm_client import ask_ollama


def validate_semantic_claims(answer, retrieved_context):

    context = "\n".join(retrieved_context)

    prompt = f"""
    You are a factual claim evaluator.

    Compare the chatbot answer against the retrieved context.

    Retrieved context:
    {context}

    Chatbot answer:
    {answer}

    Check whether every factual claim in the answer
    is supported by the retrieved context.

    Return only one word:
    PASS - if all factual claims are supported.
    FAIL - if any factual claim is unsupported or contradictory.
    """

    result = ask_ollama(prompt).strip().upper()

    if result.startswith("PASS"):
        return True

    return False
