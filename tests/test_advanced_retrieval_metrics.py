
from utils.advanced_retrieval_metrics import (
    precision_at_k,
    recall_at_k,
    reciprocal_rank,
    hit_rate_at_k
)


def test_advanced_retrieval_metrics():

    retrieved = ["DOC_1", "DOC_3", "DOC_2", "DOC_5"]
    relevant = ["DOC_2", "DOC_3"]

    precision = precision_at_k(retrieved, relevant, 3)
    recall = recall_at_k(retrieved, relevant, 3)
    mrr = reciprocal_rank(retrieved, relevant)
    hit_rate = hit_rate_at_k(retrieved, relevant, 3)

    print("\nPrecision@3:", precision)
    print("Recall@3:", recall)
    print("MRR:", mrr)
    print("Hit Rate@3:", hit_rate)

    assert round(precision, 2) == 0.67
    assert recall == 1.0
    assert mrr == 0.5
    assert hit_rate == 1
