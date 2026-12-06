
from utils.semantic_claim_validator import validate_semantic_claims


def test_supported_answer():

    context = [
        "Prepaid SIM validity is 30 days."
    ]

    answer = "Your prepaid connection remains active for 30 days."

    result = validate_semantic_claims(answer, context)

    assert result is True


def test_unsupported_answer():

    context = [
        "Prepaid SIM validity is 30 days."
    ]

    answer = "Your prepaid connection remains active for three months."

    result = validate_semantic_claims(answer, context)

    assert result is False
