
def calculate_context_precision(relevant_chunks, retrieved_chunks):

    if not retrieved_chunks:
        return 0

    return relevant_chunks / retrieved_chunks


def calculate_context_recall(retrieved_information, total_information):

    if total_information == 0:
        return 0

    return retrieved_information / total_information
