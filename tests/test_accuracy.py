from utils.llm_client import ask_ollama


def test_llm_accuracy():
    prompt = """
    According to the following information:
    Arun has 5 GB of remaining mobile data.

    Question: How much data does Arun have remaining?
    """
    response = ask_ollama(prompt)
    expected_answer = "5 GB"

    print("LLM response:", response)

    assert expected_answer.lower() in response.lower(), (
        f"Expected {expected_answer}, but got: {response}"
    )
