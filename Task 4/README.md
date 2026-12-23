# Mini Support Assistant

## Project Description

This project is a Mini Support Assistant for a software company. It helps customers by answering product questions, classifying support tickets, extracting customer details, and checking customer and order information.

The project uses Python, Ollama, FastAPI, and ChromaDB.

## Features

1. **Ticket Classification** – Classifies support tickets into Billing, Technical, or Account.
2. **JSON Extraction** – Extracts customer details from messages.
3. **Tool Calling** – Uses customer and order tools to retrieve information.
4. **PDF Question Answering** – Answers product questions using the product manual.
5. **RAG System** – Splits the PDF into chunks, creates embeddings, and stores them in ChromaDB.
6. **FastAPI** – Provides API endpoints to access the assistant.

## Technologies Used

- Python
- Ollama (qwen2.5:3b)
- FastAPI
- Uvicorn
- ChromaDB
- Sentence Transformers
- LangChain Text Splitters
- Pydantic
- PyPDF

## Installation

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Make sure Ollama is installed and the model is available:

```bash
ollama pull qwen2.5:3b
```

## Run the Project

Start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/classify` | Classify support tickets |
| POST | `/ask` | Ask questions about the product manual |
| POST | `/chat` | Ask customer and order questions |

POST /evaluate - Tests multiple product questions at once.

## RAG Implementation

The product manual is loaded using PyPDF.

The PDF text is divided into chunks using RecursiveCharacterTextSplitter.

- Chunk size: 512
- Chunk overlap: 50
- Embedding model: all-MiniLM-L6-v2
- Vector database: ChromaDB
- Retrieved chunks: Top 3
- Page numbers are stored as metadata.

The assistant uses Ollama to generate answers based only on the retrieved context. If the information is not available, it should respond with "I don't know."

## Testing Results

| Test | Expected Result | Observed Result |
|---|---|---|
| Ticket classification | Billing | Passed |
| Password reset question | Answer from manual | Passed |
| Unsupported product question | I don't know | Passed |
| Order lookup for ID 1001 | Handle missing order | Passed |

The API endpoints were tested using FastAPI Swagger documentation.

The full assignment evaluation of 6 answerable and 4 unanswerable questions should also be completed and recorded.

## Failure Analysis

During testing, an initial product question was entered incorrectly. After entering a proper question, the RAG system returned the correct answer with its source page.

No incorrect answer was identified in the successful tests above. Further testing is needed to check retrieval and generation errors across the full evaluation set.

## Conclusion

The Mini Support Assistant combines ticket classification, JSON extraction, tool calling, and PDF-based question answering in one application.

It uses local Ollama models and ChromaDB for retrieval, with FastAPI providing the API endpoints.