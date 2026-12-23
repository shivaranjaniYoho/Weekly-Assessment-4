
import ollama
import json
from pydantic import BaseModel, EmailStr, ValidationError

MODEL = "qwen2.5:3b"


# Define the expected customer information
class CustomerTicket(BaseModel):
    name: str
    email: EmailStr
    issue: str


def extract_customer_details(message):

    prompt = f"""
    Extract customer information from the message.

    Return only valid JSON with these fields:
    name, email, issue.

    Message: {message}
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json"
    )

    try:
        # Convert AI response into Python data
        data = json.loads(response.message.content)

        # Validate the extracted information
        customer = CustomerTicket(**data)

        return customer.model_dump(mode="json")

    except (json.JSONDecodeError, ValidationError) as error:
        return {"error": str(error)}


# Test the JSON extractor
if __name__ == "__main__":

    message = (
        "My name is Rahul, my email is rahul@gmail.com, "
        "and my issue is that I cannot log in."
    )

    result = extract_customer_details(message)

    print("Extracted Customer Details:")
    print(json.dumps(result, indent=4))
