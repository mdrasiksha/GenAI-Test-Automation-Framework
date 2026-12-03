
from utils.llm_client import ask_ollama


def test_llm_returns_response():

    prompt = "In two sentences, explain API testing."

    response = ask_ollama(prompt)

    assert response is not None

    assert len(response.strip()) > 0

    print("\nLLM Response:", response)

