
from ticket_model import TicketInfo
from pydantic import ValidationError

# Deliberately invalid JSON data
invalid_json = """
{
    "customer_name": "Rahul",
    "product": "Windows Pro",
    "issue_type": "Login Issue",
    "urgency": 8,
    "summary": "Cannot log in"
}
"""

# Test three failed attempts
for attempt in range(1, 4):

    print(f"\nAttempt {attempt}")

    try:
        TicketInfo.model_validate_json(invalid_json)

    except ValidationError:
        print("Validation Error")

print("\nFailed after 3 attempts.")
print("Program completed without crashing.")
