
from pdf_qa import answer_question

questions = [
    # Answerable questions
    "How do I reset my password?",
    "What should I do if I cannot log in?",
    "How can I access the ABC Software platform?",
    "What should I do if I forget my login details?",
    "Where can I find help with account access?",
    "What is the password reset option used for?",

    # Unanswerable questions
    "What is the CEO's favourite food?",
    "How old is the company founder?",
    "How many employees work at the company?",
    "What is the company's annual profit?"
]

for i, question in enumerate(questions, start=1):

    print("\n" + "=" * 50)
    print(f"TEST {i}")
    print("Question:", question)

    result = answer_question(question)

    print("Answer:", result["answer"])
    print("Sources:", result["sources"])
