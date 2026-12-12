
import json
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent
EMBEDDINGS_FILE = BASE_DIR / "data" / "embeddings.json"

TOP_K = 3
SCORE_THRESHOLD = 0.50


def search_policy(question):
    with open(EMBEDDINGS_FILE, "r", encoding="utf-8") as file:
        stored_data = json.load(file)

    model_name = stored_data["model_name"]
    chunks = stored_data["chunks"]

    embeddings = np.array(
        stored_data["embeddings"],
        dtype=np.float32
    )

    model = SentenceTransformer(model_name)

    question_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    # Compare the question with every stored chunk.
    scores = np.dot(embeddings, question_embedding)

    best_indices = np.argsort(scores)[::-1][:TOP_K]

    results = []

    for index in best_indices:
        chunk = chunks[index]

        results.append({
            "score": float(scores[index]),
            "document": chunk["document_name"],
            "page": chunk["page_number"],
            "text": chunk["text"]
        })

    return results



if __name__ == "__main__":
    question = input("Ask a question about school policies: ")

    results = search_policy(question)

    if not results or results[0]["score"] < SCORE_THRESHOLD:
        print("\nI could not find reliable information about this question in the provided school policies.")
    else:
        print("\nTop matching policy sections:\n")

        for result in results:
            print(f"Similarity score: {result['score']:.3f}")
            print(f"Document: {result['document']}")
            print(f"Page: {result['page']}")
            print(f"Text: {result['text']}")
            print("-" * 60)
