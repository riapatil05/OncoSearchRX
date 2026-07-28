import os
import json
import faiss
import numpy as np
import ollama

from sentence_transformers import SentenceTransformer

# Global variables
knowledge_base = None
index = None
embedding_model = None


def load_models(data_dir):
    """
    Load the embedding model, FAISS index,
    and knowledge base into memory.
    """

    global knowledge_base
    global index
    global embedding_model

    # Knowledge Base
    with open(
        os.path.join(data_dir, "02 - knowledge_base.json"),
        "r",
        encoding="utf-8"
    ) as f:
        knowledge_base = json.load(f)

    # FAISS Index
    index = faiss.read_index(
        os.path.join(data_dir, "04 - drug_vector_index.faiss")
    )

    # Embedding Model
    embedding_model = SentenceTransformer(
        "BAAI/bge-small-en-v1.5"
    )

    print("Knowledge Base Loaded")
    print("FAISS Index Loaded")
    print("Embedding Model Loaded")

def retrieve_documents(query, top_k=3):
    """
    Retrieve the most relevant documents
    from the FAISS vector database.
    """

    query_embedding = embedding_model.encode(
        query,
        normalize_embeddings=True,
        convert_to_numpy=True
    )

    query_embedding = (
        query_embedding
        .astype("float32")
        .reshape(1, -1)
    )

    scores, indices = index.search(
        query_embedding,
        top_k
    )

    retrieved_docs = []

    for score, idx in zip(scores[0], indices[0]):

        retrieved_docs.append({
            "score": float(score),
            "document": knowledge_base[idx]["document"],
            "metadata": knowledge_base[idx]["metadata"],
            "raw_data": knowledge_base[idx].get("raw_data", {})
        })

    return retrieved_docs

def generate_answer(query, retrieved_docs):
    """
    Construct the RAG prompt and
    generate an answer using Ollama.
    """

    context = ""

    for i, doc in enumerate(retrieved_docs, start=1):

        context += f"""
Document {i}

{doc['document']}

----------------------------------------------------
"""

    prompt = f"""
You are OncoSearchRx, an AI assistant specialised in oncology and pharmacology.

Answer ONLY using the supplied context.

If the answer cannot be found in the context, say:

"I could not find enough information in the knowledge base to answer this question."

Never invent facts.
Never use outside knowledge.

Context:

{context}

Question:

{query}

Answer:
"""

    response = ollama.chat(

        model="phi3:mini",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]

def ask(query, top_k=3):
    """
    Complete RAG pipeline.

    Returns
    -------
    dict
        query
        answer
        retrieved_documents
    """

    retrieved_docs = retrieve_documents(
        query,
        top_k
    )

    answer = generate_answer(
        query,
        retrieved_docs
    )

    return {
        "success": True,
        "query": query,
        "answer": answer,
        "retrieved_documents": retrieved_docs
    }

