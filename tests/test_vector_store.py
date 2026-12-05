
from utils.vector_store import add_document, search_documents

def test_store_and_retrieve_documents():

    # Add sample company documents
    add_document(
        "doc1",
        "Prepaid SIM validity is 30 days."
    )

    add_document(
        "doc2",
        "Postpaid customers receive monthly bills."
    )

    add_document(
        "doc3",
        "Customers can recharge their prepaid SIM online."
    )

    # Search using a question
    results = search_documents(
        "How long is prepaid SIM valid?",
        top_k=2
    )

    print("\nRetrieved documents:")
    print(results["documents"])

    # Validate retrieval
    assert len(results["documents"][0]) > 0
    assert "prepaid" in results["documents"][0][0].lower()
