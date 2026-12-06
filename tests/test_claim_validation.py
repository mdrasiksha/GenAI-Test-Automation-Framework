
from utils.hallucination_validator import find_unsupported_claims


def test_supported_claim():

    answer = "Prepaid SIM validity is 30 days."

    context = ["Prepaid SIM validity is 30 days."]

    unsupported = find_unsupported_claims(answer, context)

    assert unsupported == []


def test_fabricated_claim():

    answer = "Prepaid SIM validity is 90 days."

    context = ["Prepaid SIM validity is 30 days."]

    unsupported = find_unsupported_claims(answer, context)

    print("\nUnsupported Claims:", unsupported)

    assert "90 days" in unsupported
