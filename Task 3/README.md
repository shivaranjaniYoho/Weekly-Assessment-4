# Mini Support Assistant

## About the Project

This project is a simple AI-based support assistant created using Python and a local Ollama model.

It helps a software company handle basic customer support tasks.

## Features

1. **Ticket Classification** – Classifies support tickets into Billing, Technical, and Account categories.
2. **JSON Extraction** – Extracts customer information and validates it using Pydantic.
3. **Tool Calling** – Uses two tools to get customer and order information.
4. **PDF Question Answering** – Reads a product manual and answers questions using the available information.

## Technologies Used

- Python
- Ollama (Qwen 2.5 3B)
- SQLite
- Pydantic
- PyPDF
- ReportLab

## Tools Created

**get_customer(customer_id)**

Gets customer information from a sample Python dictionary.

**get_order_status(order_id)**

Gets order information from an SQLite database.

The AI model can decide when to call these tools.

## Example Tool Calling

**Question:**

Which plan is customer 2 on and where is order 1042?

**Result:**

Customer 2 is on the Premium plan and order 1042 is out for delivery.

## PDF Question Answering

The assistant reads the product manual and answers questions using its content.

If the information is not available, it responds with "I don't know."

## How to Run

1. Install Python.
2. Install Ollama and download the Qwen model.
3. Install the required libraries:

   `python -m pip install -r requirements.txt`

4. Run the database:

   `python database.py`

5. Run the assistant:

   `python main.py`

## Conclusion

This project helped me understand basic AI tool calling, ticket classification, JSON validation, SQLite database operations, and PDF question answering using a local AI model.