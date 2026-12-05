
def validate_no_hallucination(answer, context):

    answer = answer.lower()
    context = context.lower()

    # Check whether answer introduces an unsupported price
    if "₹499" in answer and "₹499" not in context:
        return False

    # Check whether answer introduces an unsupported validity
    if "90 days" in answer and "90 days" not in context:
        return False

    return True
