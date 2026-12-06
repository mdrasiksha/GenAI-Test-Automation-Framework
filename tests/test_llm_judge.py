
from utils.llm_judge import evaluate_faithfulness


def test_llm_judge_supported_answer():

    context = "Prepaid SIM validity is 30 days."

    answer = "Prepaid SIM validity is 30 days."

    result = evaluate_faithfulness(answer, context)

    print("\nJudge Result:", result)

    assert result["verdict"] == "PASS"


def test_llm_judge_unsupported_answer():

    context = "Prepaid SIM validity is 30 days."

    answer = "Prepaid SIM validity is 90 days."

    result = evaluate_faithfulness(answer, context)

    print("\nJudge Result:", result)

    assert result["verdict"] == "FAIL"
