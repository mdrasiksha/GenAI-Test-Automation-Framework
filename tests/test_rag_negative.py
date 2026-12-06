
from utils.rag_pipeline import ask_rag


def test_rag_does_not_hallucinate():

    question = "What is the validity of an international roaming package?"

    answer = ask_rag(question)

    print("\nGenerated Answer:", answer)

    expected_response = "I don't know based on the available information."

    assert expected_response.lower() in answer.lower(), (
        "Chatbot generated an unsupported answer!"
    )
