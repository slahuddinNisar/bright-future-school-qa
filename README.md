# Bright Future School – Document Q&A

## Project Overview

This project is being developed for Ezitech to help Bright Future School staff find information in school policy documents.

The project uses sample policy documents and a Python pipeline to extract text, divide it into smaller chunks, and preserve source information for future answers and citations.

**Important:** All policy documents in this repository are generated sample data. They are not official Bright Future School policies.

## Project Structure

```text
bright-future-school-qa/
│
├── docs/                   # Sample school policy PDFs and text files
├── scripts/
│   └── build_chunks.py     # PDF loading and chunking pipeline
├── data/
│   └── chunks.json         # Generated policy chunks
├── requirements.txt        # Python dependencies
└── README.md
```

## Sample Policy Documents

The sample corpus contains eight policies:

1. Fees Policy
2. Attendance Policy
3. Behaviour Policy
4. Exams Policy
5. IT Use Policy
6. Safeguarding Policy
7. Student Leave Policy
8. Admissions Policy

## Technology Used

- Python
- pypdf – to extract text from PDF files
- JSON – to store the generated chunks
- SQLite is not required for this version.

## Chunking Method

The pipeline reads each PDF page separately and extracts its text.

The extracted text is divided into overlapping chunks using these settings:

- Chunk size: 500 characters
- Chunk overlap: 100 characters

The overlap helps preserve context when information is split between neighbouring chunks.

Each chunk stores:

- `chunk_id`
- `document_name`
- `page_number`
- `chunk_number`
- `text`

Keeping the document name and page number allows the future Q&A application to identify the source of an answer.

## Setup Instructions

Create and activate a Python virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the required dependency:

```powershell
python -m pip install -r requirements.txt
```

## Rebuild the Chunks

Whenever a policy PDF is added or updated inside the `docs` folder, run:

```powershell
python scripts/build_chunks.py
```

The script reads all PDF files in the `docs` folder and rebuilds:

```text
data/chunks.json
```

## Current Status

Task 1 is complete:

- Eight generated sample policy documents created.
- PDF text extraction implemented.
- Overlapping chunking implemented.
- Document and page metadata preserved.
- Chunks saved locally in JSON format.

## Limitations

- The documents contain generated sample information, not real school policies.
- The pipeline currently reads PDF files only.
- PDFs must contain selectable text; scanned image-only PDFs may not produce extractable text.
- Chunk size and overlap are initial settings and may be adjusted during evaluation.