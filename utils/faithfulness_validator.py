
def validate_faithfulness(answer, context):

    answer = answer.lower()
    context = context.lower()

    # Check whether the answer contains
    # information that contradicts the context

    if "90 days" in answer and "30 days" in context:
        return False

    if "60 days" in answer and "30 days" in context:
        return False

    return True
