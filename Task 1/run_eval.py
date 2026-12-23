
import json
from main import classify_ticket


def run_eval(version):
    correct = 0
    total = 0

    # Read golden dataset
    with open("golden.jsonl", "r", encoding="utf-8") as file:

        for line in file:
            data = json.loads(line)

            ticket = data["ticket"]
            expected = data["category"]

            # Get prediction from Ollama
            prediction = classify_ticket(ticket, version)

            # Compare prediction with correct answer
            prediction = prediction.strip().lower()
            expected = expected.strip().lower()

            total += 1

            if prediction == expected:
                correct += 1

            print("Ticket:", ticket)
            print("Expected:", expected)
            print("Predicted:", prediction)
            print("-------------------------")

    accuracy = (correct / total) * 100

    print(f"Version {version} Accuracy: {accuracy:.2f}%")

    return accuracy


if __name__ == "__main__":
    print("\nEvaluating Classifier V1")
    accuracy_v1 = run_eval(1)

    print("\nEvaluating Classifier V2")
    accuracy_v2 = run_eval(2)

    print("\nAccuracy Comparison")
    print("V1 Accuracy:", accuracy_v1, "%")
    print("V2 Accuracy:", accuracy_v2, "%")

    difference = accuracy_v2 - accuracy_v1

    print("Accuracy Difference:", difference, "percentage points")
