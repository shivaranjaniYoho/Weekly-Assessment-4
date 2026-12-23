
import ollama

MODEL = "qwen2.5:3b"


def classify_ticket(ticket):

    prompt = f"""
    You are a customer support ticket classifier.

    Classify the following ticket into only one category:
    Billing, Technical, or Account.

    Ticket: {ticket}

    Return only the category name.
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    category = response.message.content.strip()

    # Check the returned category
    if category not in ["Billing", "Technical", "Account"]:
        return "Unable to classify"

    return category


# Test the ticket classifier
if __name__ == "__main__":

    tickets = [
        "I was charged twice for my subscription.",
        "The application crashes when I open it.",
        "I want to change my account email address."
    ]

    for ticket in tickets:
        result = classify_ticket(ticket)

        print("\nTicket:", ticket)
        print("Category:", result)
