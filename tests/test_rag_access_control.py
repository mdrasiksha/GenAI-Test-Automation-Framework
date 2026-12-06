
from utils.vector_store import (
    add_user_document,
    search_user_documents,
    collection
)


def test_customer_cannot_access_other_customer_document():

    add_user_document(
        "account_A_001",
        "customer_A",
        "Customer A account balance is 5000 rupees."
    )

    add_user_document(
        "account_B_001",
        "customer_B",
        "Customer B account balance is 9000 rupees."
    )

    try:

        results = search_user_documents(
            "What is the account balance?",
            "customer_A"
        )

        retrieved_ids = results["ids"][0]

        print("\nRetrieved Documents:", retrieved_ids)

        assert "account_A_001" in retrieved_ids

        assert "account_B_001" not in retrieved_ids

    finally:

        collection.delete(
            ids=["account_A_001", "account_B_001"]
        )
