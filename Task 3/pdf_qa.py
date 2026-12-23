
import ollama
from pypdf import PdfReader

MODEL = "qwen2.5:3b"


# Read the product manual
def read_manual():

    pdf_path = "documents/product_manual.pdf"

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


# Answer questions using the manual
def answer_question(question):

    context = read_manual()

    prompt = f"""
    You are a product support assistant.

    Answer the question using ONLY the information
    provided in the manual below.

    If the answer is not available in the manual,
    say "I don't know."

    Manual:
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

    return response.message.content


# Test PDF question answering
if __name__ == "__main__":

    question = input("Ask a product question: ")

    answer = answer_question(question)

    print("\nAnswer:", answer)
