from utils.llm_client import ask_ollama


def test_llm_response_relevance():

    prompt = """
    Question: What is Selenium?
    Answer in two sentences.
    """

    response = ask_ollama(prompt)

    expected_keywords = [
        "browser",
        "automation",
        "web"
    ]

    matched = [
        keyword for keyword in expected_keywords
        if keyword in response.lower()
    ]

    print("LLM Response:", response)
    print("Matched keywords:", matched)

    assert len(matched) >= 2, (
        f"Answer may be irrelevant. Matched: {matched}"
    )
