
from utils.context_metrics import (
    calculate_context_precision,
    calculate_context_recall
)


def test_context_precision():

    precision = calculate_context_precision(3, 5)

    print("Context Precision:", precision)

    assert precision == 0.6


def test_context_recall():

    recall = calculate_context_recall(4, 5)

    print("Context Recall:", recall)

    assert recall == 0.8
