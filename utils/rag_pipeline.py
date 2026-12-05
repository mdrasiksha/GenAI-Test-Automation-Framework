
from utils.vector_store import search_documents
from utils.llm_client import ask_ollama


def ask_rag(question):

    # Step 1: Retrieve relevant documents
    results = search_documents(question, top_k=2)

    retrieved_documents = results["documents"][0]

    # Step 2: Combine retrieved documents
    context = "\n".join(retrieved_documents)

    # Step 3: Build the prompt
    prompt = f"""
    Answer the question using ONLY the context below.

    If the answer is not available in the context,
    say: I don't know based on the available information.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    # Step 4: Generate answer using Llama 3.2
    answer = ask_ollama(prompt)

    return answer
