
from utils.hallucination_validator import validate_no_hallucination


def test_supported_answer():

    context = "Prepaid SIM validity is 30 days."

    answer = "Prepaid SIM validity is 30 days."

    result = validate_no_hallucination(answer, context)

    assert result is True


def test_unsupported_price():

    context = "Prepaid SIM validity is 30 days."

    answer = "Prepaid SIM validity is 30 days and recharge costs ₹499."

    result = validate_no_hallucination(answer, context)

    assert result is False
