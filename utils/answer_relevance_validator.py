
def validate_answer_relevance(question, answer):

    question = question.lower()
    answer = answer.lower()

    # Simple keyword-based relevance demonstration
    if "validity" in question or "valid" in question:
        return "30 days" in answer

    if "recharge" in question:
        return "recharge" in answer

    return False
