
from math import sqrt

from utils.embedding_client import generate_embedding


def cosine_similarity(vector1, vector2):
    dot_product = sum(value1 * value2 for value1, value2 in zip(vector1, vector2))
    magnitude1 = sqrt(sum(value * value for value in vector1))
    magnitude2 = sqrt(sum(value * value for value in vector2))
    return dot_product / (magnitude1 * magnitude2)


def test_semantic_similarity():

    response1 = "Selenium is used for web browser automation."
    response2 = "Selenium automates interactions with web applications."

    embedding1 = generate_embedding(response1)
    embedding2 = generate_embedding(response2)
    similarity = cosine_similarity(embedding1, embedding2)

    print("Semantic Similarity Score:", similarity)

    assert similarity >= 0.70, (
        f"Responses are not sufficiently similar. Score: {similarity}"
    )
