
import chromadb
from utils.embedding_client import generate_embedding

# Create ChromaDB client
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# Create or access collection
collection = client.get_or_create_collection(
    name="company_documents"
)

def add_document(document_id, text):

    embedding = generate_embedding(text)

    collection.add(
        ids=[document_id],
        documents=[text],
        embeddings=[embedding]
    )

def search_documents(query, top_k=2):

    query_embedding = generate_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results
