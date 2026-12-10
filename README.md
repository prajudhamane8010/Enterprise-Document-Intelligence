# Enterprise Document Intelligence System

An intelligent document search application built using Python and Streamlit. Upload PDF or TXT documents, extract their text, and ask questions to retrieve relevant information.

## Features

- Upload PDF and TXT documents.
- Extract text from documents.
- Split text into smaller chunks.
- Search relevant information using TF-IDF.
- Retrieve supporting passages.
- Display source documents.
- Optional Ollama integration for LLM-generated answers.

## Technologies Used

- Python
- Streamlit
- PyMuPDF
- Scikit-learn
- TF-IDF
- Ollama (Optional)

## Application Screenshots

### 1. Application Interface

![Application Interface](admin.png)

### 2. Document Upload

![Document Upload](document_upload.png)

### 3. Question and Answer

![Question and Answer](question_answer.png)

## Project Structure

```text
Enterprise-Document-Intelligence/
│
├── app.py
├── document_processor.py
├── vector_store.py
├── qa_engine.py
├── requirements.txt
├── README.md
├── .gitignore
├── admin.png
├── document_upload.png
└── question_answer.png
```

## Installation Instructions

### Step 1: Clone the Repository

```bash
git clone https://github.com/prajudhamane8010/Enterprise-Document-Intelligence.git
```

### Step 2: Navigate to Project Folder

```bash
cd Enterprise-Document-Intelligence
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## How to Run the Project

Execute the following command:

```bash
streamlit run app.py
```

Open your browser at:

```text
http://localhost:8501
```

## How to Use

1. Open the application.
2. Upload a PDF or TXT document.
3. Click **Process documents**.
4. Enter a question related to the uploaded document.
5. Click **Get answer**.
6. View the relevant supporting passages.

## Optional Ollama Integration

Ollama can be used to generate natural-language answers.

Download a model:

```bash
ollama pull llama3.2:1b
```

Enable Ollama in PowerShell:

```powershell
$env:USE_OLLAMA="true"
$env:OLLAMA_MODEL="llama3.2:1b"
streamlit run app.py
```

Ollama must be installed and running locally.

## Project Status

Working starter version with PDF/TXT extraction, document chunking, TF-IDF-based retrieval, and supporting passage display. Optional Ollama answer generation is available.

## Future Improvements

- Semantic search using embeddings.
- FAISS vector database integration.
- Advanced Retrieval-Augmented Generation (RAG).
- Source citations.
- LLM answer evaluation.
- Improved document processing.

## Author

**Pranjal Dhamane**

