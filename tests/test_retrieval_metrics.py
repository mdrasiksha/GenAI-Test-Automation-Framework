
from utils.retrieval_metrics import (
    calculate_precision,
    calculate_recall
)


def test_retrieval_precision():

    retrieved = ["D1", "D2", "D3", "D5", "D6"]

    relevant = ["D1", "D2", "D3", "D4"]

    precision = calculate_precision(retrieved, relevant)

    print("Precision:", precision)

    assert precision == 0.6


def test_retrieval_recall():

    retrieved = ["D1", "D2", "D3", "D5", "D6"]

    relevant = ["D1", "D2", "D3", "D4"]

    recall = calculate_recall(retrieved, relevant)

    print("Recall:", recall)

    assert recall == 0.75
