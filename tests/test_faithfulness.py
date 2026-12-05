
from utils.faithfulness_validator import validate_faithfulness


def test_faithful_answer():

    context = "Prepaid SIM validity is 30 days."

    answer = "Prepaid SIM is valid for 30 days."

    result = validate_faithfulness(answer, context)

    assert result is True


def test_unfaithful_answer():

    context = "Prepaid SIM validity is 30 days."

    answer = "Prepaid SIM is valid for 90 days."

    result = validate_faithfulness(answer, context)

    assert result is False
