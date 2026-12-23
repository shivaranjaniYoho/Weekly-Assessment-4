
import ollama
import json
from tools import get_customer, get_order_status

MODEL = "qwen2.5:3b"

# Tools available to the AI model
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_customer",
            "description": "Get customer details using customer ID",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "integer"}
                },
                "required": ["customer_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Get order status using order ID",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "integer"}
                },
                "required": ["order_id"]
            }
        }
    }
]

# Connect tool names to Python functions
available_functions = {
    "get_customer": get_customer,
    "get_order_status": get_order_status
}


# Safely run a requested tool
def run_tool(function_name, arguments):

    if function_name not in available_functions:
        return {"error": "Unknown tool name"}

    try:
        return available_functions[function_name](**arguments)
    except (TypeError, ValueError) as error:
        return {"error": str(error)}


# Let AI decide which tools to call
def ask_assistant(question):

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful support assistant. "
                "Use the available tools when customer or order "
                "information is requested. Never guess missing data."
            )
        },
        {"role": "user", "content": question}
    ]

    response = ollama.chat(
        model=MODEL,
        messages=messages,
        tools=tools
    )

    # Handle tool calls
    while response.message.tool_calls:

        messages.append(response.message)

        for tool_call in response.message.tool_calls:

            function_name = tool_call.function.name
            arguments = tool_call.function.arguments

            print(f"\nTool: {function_name}({arguments})")

            result = run_tool(function_name, arguments)

            messages.append({
                "role": "tool",
                "name": function_name,
                "content": json.dumps(result)
            })

        response = ollama.chat(
            model=MODEL,
            messages=messages,
            tools=tools
        )

    print("\nAnswer:", response.message.content)
