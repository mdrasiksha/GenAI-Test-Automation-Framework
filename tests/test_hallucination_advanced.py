
from utils.rag_pipeline import ask_rag_with_context
from utils.hallucination_validator import validate_hallucination


def test_rag_answer_against_actual_context():

    question = "How long is prepaid SIM valid?"

    result = ask_rag_with_context(question)

    answer = result["answer"]
    context = result["context"]

    print("\nRetrieved Context:", context)
    print("\nGenerated Answer:", answer)

    is_valid = validate_hallucination(answer, context)

    assert is_valid is True, (
        "Potential hallucination detected!"
    )
