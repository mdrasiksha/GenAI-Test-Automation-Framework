
from utils.llm_client import ask_ollama
from utils.validators import validate_keywords


def test_api_testing_keywords():

    prompt = "Explain API testing in two sentences."

    response = ask_ollama(prompt)

    expected_keywords = [
        "API",
        "functionality",
        "testing"
    ]

    matched = validate_keywords(
        response,
        expected_keywords
    )

    print("LLM Response:", response)
    print("Matched keywords:", matched)

    assert len(matched) >= 2, (
        f"Expected at least 2 keywords. "
        f"Found: {matched}"
    )
