from utils.llm_client import ask_ollama


def test_llm_consistency():
    prompt = "What is API testing? Explain in one sentence."

    response1 = ask_ollama(prompt)
    response2 = ask_ollama(prompt)
    response3 = ask_ollama(prompt)


    print("\nResponse 1:", response1)
    print("\nResponse 2:", response2)
    print("\nResponse 3:", response3)

    assert response1.strip(), "Response 1 is empty"
    assert response2.strip(), "Response 2 is empty"
    assert response3.strip(), "Response 3 is empty"

