
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_FILE = BASE_DIR / "data" / "chunks.json"
OUTPUT_FILE = BASE_DIR / "data" / "embeddings.json"

# Free local embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def main():
    print("Loading chunks...")

    with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    if not chunks:
        print("No chunks found. Run build_chunks.py first.")
        return

    print(f"Found {len(chunks)} chunks.")

    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    texts = [chunk["text"] for chunk in chunks]

    print("Creating embeddings...")
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    output = {
        "model_name": MODEL_NAME,
        "chunks": chunks,
        "embeddings": embeddings.tolist()
    }

    print("Saving embeddings...")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=False)

    print("\nEmbedding creation complete!")
    print(f"Chunks processed: {len(chunks)}")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
