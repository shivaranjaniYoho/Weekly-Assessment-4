
import requests
import os
from dotenv import load_dotenv

# Load settings from .env
load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "qwen2.5:3b")
OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434"
)


def classify_ticket(ticket, version):
    # Select the prompt file
    if version == 1:
        prompt_file = "prompts/classifier_v1.txt"
    else:
        prompt_file = "prompts/classifier_v2.txt"

    # Read the prompt
    with open(prompt_file, "r", encoding="utf-8") as file:
        prompt = file.read()

    # Add the customer ticket
    full_prompt = prompt + "\n\nTicket: " + ticket

    # Send request to Ollama
    response = requests.post(
        OLLAMA_URL + "/api/generate",
        json={
            "model": MODEL_NAME,
            "prompt": full_prompt,
            "stream": False,
            "options": {
                "temperature": 0
            }
        }
    )

    response.raise_for_status()

    result = response.json()

    return result["response"].strip()


if __name__ == "__main__":
    ticket = input("Enter a support ticket: ")

    answer = classify_ticket(ticket, 2)

    print("Predicted category:", answer)
