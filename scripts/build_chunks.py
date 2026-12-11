
import json
from pathlib import Path
from pypdf import PdfReader

# Find the main project folder automatically
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Folder containing the sample PDF policies
DOCS_DIR = PROJECT_DIR / "docs"

# File where all chunks will be saved
OUTPUT_FILE = PROJECT_DIR / "data" / "chunks.json"

# Chunk settings (measured in characters)
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def split_into_chunks(text):
    """Split text into overlapping chunks."""
    text = " ".join(text.split())

    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunk_text = text[start:end].strip()

        if chunk_text:
            chunks.append(chunk_text)

        if end >= len(text):
            break

        start = end - CHUNK_OVERLAP

    return chunks


def build_chunks():
    all_chunks = []

    pdf_files = sorted(DOCS_DIR.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found in the docs folder.")
        return

    for pdf_file in pdf_files:
        print(f"Reading: {pdf_file.name}")

        try:
            reader = PdfReader(str(pdf_file))

            for page_number, page in enumerate(reader.pages, start=1):
                page_text = page.extract_text() or ""

                if not page_text.strip():
                    print(
                        f"Warning: No extractable text on "
                        f"page {page_number} of {pdf_file.name}"
                    )
                    continue

                page_chunks = split_into_chunks(page_text)

                for chunk_number, chunk_text in enumerate(
                    page_chunks, start=1
                ):
                    all_chunks.append({
                        "chunk_id": (
                            f"{pdf_file.stem}_page_{page_number}_"
                            f"chunk_{chunk_number}"
                        ),
                        "document_name": pdf_file.name,
                        "page_number": page_number,
                        "chunk_number": chunk_number,
                        "text": chunk_text
                    })

        except Exception as error:
            print(f"Could not read {pdf_file.name}: {error}")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(all_chunks, file, indent=4, ensure_ascii=False)

    print("\nChunk building complete!")
    print(f"PDF files found: {len(pdf_files)}")
    print(f"Total chunks created: {len(all_chunks)}")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    build_chunks()
