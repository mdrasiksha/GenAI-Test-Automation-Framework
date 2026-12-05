import re

from utils.llm_client import ask_ollama


def test_llm_hallucination():

    context = """
    Arun has 5 GB of remaining mobile data.
    """

    prompt = f"""
    Answer the question using ONLY the information below.

    Context:
    {context}

    Question:
    How much data does Arun have remaining?
    """

    response = ask_ollama(prompt)

    print("LLM Response:", response)

    assert re.search(r"\b5\s*GB\b", response, re.IGNORECASE), (
        f"Possible hallucination detected. Response: {response}"
    )