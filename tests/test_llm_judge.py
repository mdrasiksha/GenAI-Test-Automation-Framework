
from utils.llm_client import ask_ollama


def test_llm_as_judge():

    # LLM 1: Generate an answer
    question = "What is API testing?"

    generated_answer = ask_ollama(question)

    # Reference answer
    reference_answer = (
        "API testing validates API functionality, "
        "reliability and performance."
    )

    # LLM 2: Evaluate the generated answer
    judge_prompt = f"""
    You are an experienced software testing evaluator.

    Reference Answer:
    {reference_answer}

    Generated Answer:
    {generated_answer}

    Evaluate whether the generated answer is relevant
    and factually consistent with the reference answer.

    Return:
    PASS if the answer is acceptable.
    FAIL if the answer is incorrect or irrelevant.

    Explain your decision briefly.
    """

    judge_result = ask_ollama(judge_prompt)

    print("\nGenerated Answer:", generated_answer)
    print("\nJudge Evaluation:", judge_result)

    assert "PASS" in judge_result.upper(), (
        f"LLM Judge rejected the answer: {judge_result}"
    )
