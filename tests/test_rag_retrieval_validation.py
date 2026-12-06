
from utils.rag_pipeline import ask_rag_with_context


def test_retrieved_context_is_available():

    question = "How long is prepaid SIM valid?"

    result = ask_rag_with_context(question)

    answer = result["answer"]
    context = result["context"]

    print("\nRetrieved Context:", context)
    print("\nGenerated Answer:", answer)

    assert len(context) > 0

    assert any(
        "30 days" in document.lower()
        for document in context
    )
