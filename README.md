# Project 03 — Enterprise Document Intelligence System

A beginner-friendly document Q&A application. Upload PDF/TXT documents, retrieve relevant passages with TF-IDF search, and optionally generate answers with a local Ollama model.

## Features
- Upload multiple PDF and TXT files
- Extract and split document text into overlapping chunks
- Search for relevant passages using TF-IDF and cosine similarity
- Display source filenames and supporting passages
- Optional local LLM answers through Ollama
- Runs locally; uploaded files are processed in the app session

## Requirements
- Python 3.10 or newer
- VS Code
- Internet connection for installing Python packages
- Optional: Ollama for natural-language answers

## Run in VS Code (Windows)

Open this project folder in VS Code. Open **Terminal → New Terminal**, then run:

```powershell
python -m venv venv
.env\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, run this once in the terminal, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.env\Scripts\Activate.ps1
```

The app opens in your browser, usually at `http://localhost:8501`.

## Optional: enable Ollama
1. Install Ollama from https://ollama.com/
2. Open a terminal and run: `ollama pull llama3.2:1b`
3. Make sure Ollama is running.
4. In the app sidebar, check **Use local Ollama LLM**.

Without Ollama, the app still works as a document search tool and displays the most relevant passages. It does not pretend those passages are an AI-generated answer.

## Test it
- Upload a text-based PDF or a `.txt` file.
- Ask a question whose answer appears in the document.
- Expand **View supporting passages** to see the evidence and source.
- Try a question unrelated to the document; the app should say it found no relevant passage.

## Important limitations
- Scanned/image-only PDFs need OCR and are not supported in this starter version.
- TF-IDF is a lexical retrieval baseline, not a semantic vector database.
- Ollama is optional. The app sends the retrieved document passages to your local Ollama server only when you enable it.

## Project structure

```text
Project_03_Enterprise_Document_Intelligence/
├── app.py
├── document_processor.py
├── vector_store.py
├── qa_engine.py
├── requirements.txt
├── README.md
├── .gitignore
├── documents/
├── vector_db/
└── tests/
```
