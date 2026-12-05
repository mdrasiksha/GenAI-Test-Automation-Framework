
def calculate_precision(retrieved, relevant):

    if not retrieved:
        return 0

    relevant_retrieved = len(
        set(retrieved) & set(relevant)
    )

    return relevant_retrieved / len(retrieved)


def calculate_recall(retrieved, relevant):

    if not relevant:
        return 0

    relevant_retrieved = len(
        set(retrieved) & set(relevant)
    )

    return relevant_retrieved / len(relevant)
