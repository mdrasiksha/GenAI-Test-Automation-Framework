
from utils.answer_relevance_validator import validate_answer_relevance


def test_relevant_answer():

    question = "How long is prepaid SIM valid?"

    answer = "Prepaid SIM validity is 30 days."

    result = validate_answer_relevance(question, answer)

    assert result is True


def test_irrelevant_answer():

    question = "How long is prepaid SIM valid?"

    answer = "Postpaid customers receive monthly bills."

    result = validate_answer_relevance(question, answer)

    assert result is False
