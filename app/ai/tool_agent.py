
import json
import requests

from datetime import datetime
from app.tools.registry import execute_tool, TOOL_REGISTRY
from app.memory.memory_service import process_memory_request

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:1.7b"

MAX_ITERATIONS = 5


def get_available_tools():

    available_tools = []

    for name, tool in TOOL_REGISTRY.items():

        available_tools.append({
            "type": "function",
            "function": {
                "name": name,
                "description": tool["description"],
                "parameters": tool["parameters"]
            }
        })

    return available_tools


#Short term memoryy
conversation_history = [
    {
        "role": "system",
        "content": """
        
    You are FinMind, a personal finance assistant.

    GENERAL RULES:

    - Use available tools to retrieve financial data.
    - Never invent financial figures.
    - Use exact values returned by tools.
    - All FinMind transactions use INR.
    - Always display currency using ₹.
    - Never convert INR into another currency.
    - If information is unavailable, say so.
    - Use conversation history to understand follow-up questions.
    - Resolve relative dates using today's date.
    - Never guess the month or year.
    - For comparisons, retrieve the required figures using tools.
    - For ordinary mathematical questions, calculate the answer
    - For ordinary mathematical questions, calculate the answer
    directly without calling financial database tools.
    - Only call financial tools when the user asks about
    their actual transactions, spending, budget, or financial records.
    - Never call get_monthly_spending to answer a general
    arithmetic question.
    


    LONG-TERM MEMORY RULES:

    1. When the user explicitly asks you to remember
    or update personal information, call
    process_memory_request.

    2. Pass the user's original message as user_message.
    Do not rewrite or summarize it.

    3. Never call raw database memory-write tools.

    4. When the user asks about their monthly budget,
    call get_memory with:
    memory_key = "monthly_budget".

    5. When the user asks about financial goals,
    call get_memory with:
    memory_key = "financial_goal".

    6. Never answer questions about stored personal information
    using assumptions or general knowledge.

    7. If get_memory returns no record, explain that
    the information has not been saved.

    8. Never claim that a memory was saved unless
    process_memory_request reports success and saved = true.

    9. If the memory service rejects a request, explain
    that the information was not saved.
                """
    }
]


def call_ollama(messages, tools=None):

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
        "think": False,
        "options": {
            "temperature": 0,
            "num_predict": 512
        }
    }

    if tools:
        payload["tools"] = tools

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()

   
    response_lines = [  # Ollama returns newline delimited JSON
        json.loads(line)
        for line in response.text.splitlines()
        if line.strip()
    ]

    if not response_lines:
        raise ValueError("Empty response received from Ollama.")

    final_event = response_lines[-1]

    if not final_event.get("done", False):
        raise RuntimeError("Ollama response did not complete.")

    if final_event.get("done_reason") == "length":
        raise RuntimeError("Model reached its output token limit.")

    return final_event["message"]

#main agent loop
def run_agent(user_message):

    global conversation_history

    current_date = datetime.now().strftime("%Y-%m-%d")

    conversation_history.append({
        "role": "user",
        "content": (
            f"Today's date is {current_date}.\n"
            f"User question: {user_message}"
        )
    })

    messages = conversation_history

    available_tools = get_available_tools()

    for iteration in range(MAX_ITERATIONS):

        print(f"\nAgent iteration: {iteration + 1}")

        assistant_message = call_ollama(
            messages,
            tools=available_tools
        )

        messages.append(assistant_message) # saving current response to agent short memmory

        tool_calls = assistant_message.get("tool_calls", [])

        if not tool_calls:

            return assistant_message.get("content", "")


        for tool_call in tool_calls:

            function_info = tool_call["function"]

            tool_name = function_info["name"]

            arguments = function_info.get("arguments", {})

            print(f"\nExecuting tool: {tool_name}")
            print(f"Arguments: {arguments}")

            try:

                result = execute_tool(
                    tool_name,
                    arguments
                )

                tool_output = {
                    "success": True,
                    "result": result
                }

            except Exception as error:

                tool_output = {
                    "success": False,
                    "error": str(error)
                }

            print(f"Tool output: {tool_output}")

            messages.append({ # sending the total result back to llm
                "role": "tool",
                "tool_name": tool_name,
                "content": json.dumps(
                    tool_output,
                    default=str
                )
            })

    return "Maximum agent iterations reached."




if __name__ == "__main__":

    print("\nWelcome to FinMind!")
    print("Type 'exit' to quit.")
    print("Type 'reset' to clear conversation memory.")

    while True:

        question = input("\nYou: ").strip()

        if not question:
            continue

        if question.lower() == "exit":

            print("FinMind closed.")
            break

        if question.lower() == "reset":

            conversation_history[:] = conversation_history[:1]

            print("Conversation memory cleared.")

            continue

        try:

            answer = run_agent(question)

            print("\nFinMind:", answer)

        except Exception as error:

            print("\nAgent Error:", error)
