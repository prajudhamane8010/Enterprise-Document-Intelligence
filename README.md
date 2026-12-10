# Enterprise Document Intelligence System

## Project Introduction
An intelligent document search application built using Python and Streamlit. It allows users to upload PDF and TXT documents and retrieve relevant information by asking questions.

## Features
- PDF and TXT document upload
- Automatic text extraction
- Document text chunking
- TF-IDF-based document search
- Relevant passage retrieval
- Supporting source display
- Optional Ollama integration

## Technologies Used
- Python
- Streamlit
- PyMuPDF
- Scikit-learn
- TF-IDF
- Ollama (Optional)

## Project Structure

```text
Enterprise-Document-Intelligence/
├── app.py
├── document_processor.py
├── vector_store.py
├── qa_engine.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL


Navigate to the project:

```bash
cd Enterprise-Document-Intelligence


Create virtual environment:

```bash
python -m venv venv


Activate environment (Windows):

```powershell
.\venv\Scripts\Activate.ps1


Install dependencies:

```bash
pip install -r requirements.txt

## Run the Application

```bash
streamlit run app.py

Open your browser at:

http://localhost:8501

## How to Use
1. Upload a PDF or TXT document.
2. Click Process Documents.
3. Enter a question about the document.
4. Click Get Answer.
5. Review the supporting passages.

## Project Status
Working starter version. PDF/TXT extraction and TF-IDF retrieval are implemented. Ollama-based answer generation is optional.

## Future Improvements
- Semantic search using embeddings
- FAISS vector database
- Advanced RAG pipeline
- Source citations
- Evaluation of answer quality

## Author
Pranjal Dhamane
