# Prompt Engineering and Golden Dataset

## Project Description

This project is a simple support ticket classifier for a software company.

It uses Ollama with the Qwen 2.5 3B model to classify customer support tickets into three categories:

- Billing
- Technical
- Account

## Tools Used

- Python
- Ollama
- Qwen 2.5 3B
- VS Code
- Git

## Project Files

- `prompts/classifier_v1.txt` – First version of the classifier prompt.
- `prompts/classifier_v2.txt` – Improved prompt using six prompt engineering parts.
- `golden.jsonl` – Contains 12 sample tickets and their correct categories.
- `main.py` – Classifies a customer support ticket.
- `run_eval.py` – Tests both prompt versions and calculates accuracy.
- `.env` – Stores local model settings.
- `.gitignore` – Prevents unnecessary files and secrets from being uploaded.

## Prompt Versions

### Version 1

The first prompt contains simple instructions to classify tickets into Billing, Technical or Account.

### Version 2

The second prompt uses six parts:

1. Role
2. Context
3. Task
4. Output format
5. Constraints
6. Examples

## Golden Dataset

The dataset contains 12 tickets:

- 4 Billing tickets
- 4 Technical tickets
- 4 Account tickets

Each ticket has its correct category for evaluation.

## Model Configuration

We used Ollama with the Qwen 2.5 3B model.

Temperature was set to 0 during evaluation.

No paid API key was required because the model runs locally.

## Evaluation Results

Both prompt versions were tested using the same 12 tickets.

| Prompt Version | Correct Tickets | Accuracy |
|---|---:|---:|
| Version 1 | 12/12 | 100% |
| Version 2 | 12/12 | 100% |

Accuracy difference: 0 percentage points.

## Observation

Both prompts achieved 100% accuracy on the golden dataset.

Version 1 worked well for the sample tickets. Version 2 provided more detailed instructions and examples, but there was no accuracy improvement in this test.

## How to Run

1. Install Python.
2. Install Ollama.
3. Download the Qwen 2.5 3B model.
4. Install the required Python packages:

   `python -m pip install requests python-dotenv`

5. Start Ollama.
6. Run the classifier:

   `python main.py`

7. Run the evaluation:

   `python run_eval.py`

## Conclusion

This project helped me understand how prompt engineering works and how to compare two prompt versions using a golden dataset.

I also learned how to use Ollama, Python and Git for a simple AI classification project.