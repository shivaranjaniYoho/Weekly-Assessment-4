
import json
import ollama

from pydantic import ValidationError
from tickets import tickets
from ticket_model import TicketInfo


# Ollama model
MODEL_NAME = "qwen2.5:3b"


def extract_ticket(ticket):

    prompt = f"""
    Extract the following customer support ticket.

    Return JSON with these fields:
    customer_name, product, issue_type, urgency, summary.

    Urgency must be between 1 and 5.

    Customer ticket:
    {ticket}
    """

    # Try up to 3 times
    for attempt in range(1, 4):

        print(f"\nAttempt {attempt}")

        try:

            # Test an invalid urgency on the first ticket
            if attempt == 1 and ticket == tickets[0]:

                result = """
                {
                    "customer_name": "Rahul",
                    "product": "Windows Pro",
                    "issue_type": "Login Issue",
                    "urgency": 8,
                    "summary": "Cannot log in"
                }
                """

            else:

                response = ollama.chat(
                    model=MODEL_NAME,
                    format=TicketInfo.model_json_schema(),
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                result = response["message"]["content"]

            # Validate the JSON response
            ticket_info = TicketInfo.model_validate_json(result)

            print("Validation successful!")

            return ticket_info.model_dump()

        except ValidationError as error:

            print("Validation Error:")
            print(error)

            # Send the error back to Ollama
            prompt += f"""

            Your previous JSON had a validation error.
            Please correct the JSON.

            Error:
            {error}

            Return only valid JSON.
            """

        except Exception as error:

            print("Error:", error)

            return {
                "success": False,
                "error": str(error)
            }

    # If all 3 attempts fail
    print("Failed after 3 attempts.")

    return {
        "success": False,
        "error": "Could not extract valid ticket information after 3 attempts."
    }


# Main program
if __name__ == "__main__":

    for number, ticket in enumerate(tickets, start=1):

        print("\n" + "=" * 50)
        print(f"Customer Ticket {number}")
        print("=" * 50)

        result = extract_ticket(ticket)

        print("\nFinal Result:")
        print(json.dumps(result, indent=4))
