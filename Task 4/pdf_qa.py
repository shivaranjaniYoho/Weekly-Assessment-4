
import ollama
import chromadb

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter

MODEL = "qwen2.5:3b"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Load embedding model
embedding_model = SentenceTransformer(EMBEDDING_MODEL)

# Create ChromaDB storage
client = chromadb.PersistentClient(path="data/chroma_db")

collection = client.get_or_create_collection(
    name="product_manual"
)


# Read PDF and split into chunks
def build_vector_store():

    if collection.count() > 0:
        print("Manual already stored in ChromaDB.")
        return

    reader = PdfReader("documents/product_manual.pdf")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=512,
        chunk_overlap=50
    )

    documents = []
    metadatas = []
    ids = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        chunks = splitter.split_text(text)

        for chunk_number, chunk in enumerate(chunks):

            documents.append(chunk)
            metadatas.append({"page": page_number})
            ids.append(f"page_{page_number}_chunk_{chunk_number}")

    if not documents:
        print("No text found in the PDF.")
        return

    embeddings = embedding_model.encode(documents).tolist()

    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )

    print(f"Stored {len(documents)} chunks in ChromaDB.")


# Retrieve relevant chunks and answer questions
def answer_question(question):

    build_vector_store()

    query_embedding = embedding_model.encode(
        [question]
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=3
    )

    if not results["documents"] or not results["documents"][0]:
        return {
            "answer": "I don't know.",
            "sources": []
        }

    chunks = results["documents"][0]
    metadata = results["metadatas"][0]

    context = ""

    for chunk, details in zip(chunks, metadata):
        context += (
            f"\nPage {details['page']}:\n{chunk}\n"
        )

    prompt = f"""
You are a product support assistant.

Answer ONLY using the information in the context.
Do not use outside knowledge or make up information.

If the answer is not clearly available in the context,
reply exactly: I don't know.

Context:
{context}

Question: {question}

Answer:
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response.message.content.strip()

    if answer.lower().replace(".", "").strip() == "i don't know":
        return {
        "answer": "I don't know.",
        "sources": []
    }

    for details in metadata:
        page = details["page"]

        if {"page": page} not in sources:
            sources.append({"page": page})

    return {
        "answer": answer,
        "sources": sources
    }


# Test PDF question answering
if __name__ == "__main__":

    question = input("Ask a product question: ")

    result = answer_question(question)

    print("\nAnswer:", result["answer"])
    print("Sources:", result["sources"])
