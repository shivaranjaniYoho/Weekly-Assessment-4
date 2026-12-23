from tool_assistant import ask_assistant
from tools import get_customer, get_order_status
from ticket_classifier import classify_ticket
from json_extractor import extract_customer_details
from pdf_qa import answer_question


def main():

    print("\n===== MINI SUPPORT ASSISTANT =====")

    while True:

        print("\nChoose an option:")
        print("1. Classify Support Ticket")
        print("2. Extract Customer Details")
        print("3. Check Customer and Order Details")
        print("4. Ask Product Manual Question")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        # Ticket classification
        if choice == "1":
            ticket = input("Enter support ticket: ")
            result = classify_ticket(ticket)
            print("\nTicket Category:", result)

        # JSON extraction
        elif choice == "2":
            message = input("Enter customer message: ")
            result = extract_customer_details(message)
            print("\nExtracted JSON:")
            print(result)

        # Customer and order information
        elif choice == "3":
            question = input("Ask about a customer or order: ")
            ask_assistant(question)
            print("3. Ask About Customer and Order Details")
        # PDF question answering
        elif choice == "4":
            question = input("Enter product question: ")
            result = answer_question(question)
            print("\nAnswer:", result)

        elif choice == "5":
            print("Thank you for using Mini Support Assistant!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
