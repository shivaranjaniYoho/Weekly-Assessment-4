
from fastapi import FastAPI
from pydantic import BaseModel

from tool_assistant import ask_assistant
from ticket_classifier import classify_ticket
from pdf_qa import answer_question

app = FastAPI(title="Mini Support Assistant")


# Request models
class TicketRequest(BaseModel):
    ticket: str


class QuestionRequest(BaseModel):
    question: str

class BatchQuestionRequest(BaseModel):
    questions: list[str]


# Home endpoint
@app.get("/")
def home():
    return {"message": "Mini Support Assistant API is running"}


# Classify support tickets
@app.post("/classify")
def classify(request: TicketRequest):

    result = classify_ticket(request.ticket)

    return {
        "category": result
    }


# Answer product questions using RAG
@app.post("/ask")
def ask(request: QuestionRequest):

    result = answer_question(request.question)

    return result


# Chat using customer and order tools
@app.post("/chat")
def chat(request: QuestionRequest):

    result = ask_assistant(request.question)

    return {
        "answer": result
    }

# Test multiple RAG questions at once
@app.post("/evaluate")
def evaluate(request: BatchQuestionRequest):

    results = []

    for question in request.questions:

        result = answer_question(question)

        results.append({
            "question": question,
            "answer": result["answer"],
            "sources": result["sources"]
        })

    return {"results": results}