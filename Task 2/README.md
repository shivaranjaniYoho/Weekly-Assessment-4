# Mini Support Assistant

## Project Description

This project is a simple Mini Support Assistant for a software company.

It uses a local Ollama model to extract information from customer support tickets and convert it into structured JSON.

Pydantic is used to validate the extracted information.

## Technologies Used

- Python
- Ollama
- Qwen 2.5 3B
- Pydantic
- JSON

## Project Files

- `tickets.py` – Contains five sample customer support tickets.
- `ticket_model.py` – Contains the Pydantic TicketInfo model.
- `extract_tickets.py` – Extracts ticket information using Ollama and validates the JSON.
- `test_failure.py` – Tests the three-attempt validation failure scenario.
- `requirements.txt` – Contains the required Python packages.

## Ticket Information

The TicketInfo model contains:

- customer_name
- product
- issue_type
- urgency
- summary

Urgency must be between 1 and 5.

## How It Works

1. Five customer support tickets are provided.
2. Ollama reads each ticket.
3. The model extracts the required information in JSON format.
4. Pydantic validates the JSON using `model_validate_json()`.
5. If validation fails, the error is sent back to the model.
6. The program retries up to three times.
7. If all attempts fail, a failure message is returned without crashing.

## Validation Testing

The project was tested with five sample customer tickets.

The first ticket was deliberately given an invalid urgency value of 8.

- Attempt 1: Validation error.
- Attempt 2: Validation successful.

A separate test was also performed using invalid data three times.

The program displayed a failure message after three attempts without crashing.

## How to Run

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Make sure Ollama is running and the Qwen model is available:

```bash
ollama run qwen2.5:3b
```

Run the main program:

```bash
python extract_tickets.py
```

Run the failure test:

```bash
python test_failure.py
```

## Conclusion

This project helped me understand structured JSON output, Pydantic validation, error handling and retry mechanisms using a local AI model.