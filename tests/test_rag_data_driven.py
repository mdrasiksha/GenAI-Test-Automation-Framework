
import json
import pytest

from utils.rag_pipeline import ask_rag


# Load test data from JSON file
with open("data/rag_test_cases.json", "r") as file:
    test_cases = json.load(file)


@pytest.mark.parametrize("test_case", test_cases)
def test_rag_response(test_case):

    question = test_case["question"]
    expected_answer = test_case["expected_answer"]

    answer = ask_rag(question)

    print("\nTest ID:", test_case["test_id"])
    print("Question:", question)
    print("Generated Answer:", answer)

    assert expected_answer.lower() in answer.lower()

    for keyword in test_case["expected_keywords"]:
        assert keyword.lower() in answer.lower(), (
            f"Missing expected keyword: {keyword}"
        )
