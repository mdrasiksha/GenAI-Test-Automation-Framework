
from utils.embedding_client import generate_embedding

def test_generate_embedding():

    text = "Prepaid SIM validity is 30 days"

    embedding = generate_embedding(text)

    print("Embedding length:", len(embedding))
    print("First 5 values:", embedding[:5])

    assert len(embedding) > 0
    assert isinstance(embedding, list)
