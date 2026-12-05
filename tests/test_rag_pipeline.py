
from utils.rag_pipeline import ask_rag


def test_rag_answers_from_company_documents():

    question = "How long is prepaid SIM valid?"

    answer = ask_rag(question)

    print("\nRAG Answer:", answer)

    assert "30 days" in answer.lower(), (
        f"Expected '30 days' in answer. Got: {answer}"
    )
