import requests
import json
OLLAMA_URL = "http://localhost:11434/api/chat"

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_monthly_spending",
            "description": "Retrieve actual spending from the database for a month.",
            "parameters": {
                "type": "object",
                "properties": {
                    "month": {
                        "type": "integer"
                    },
                    "year": {
                        "type": "integer"
                    }
                },
                "required": ["month", "year"]
            }
        }
    }
]

response = requests.post(
    OLLAMA_URL,
    json = {
        "model" : "qwen3:1.7b",
        "messages" : [
            {
                "role" : "user",
                "content" : "How much did i spend in December 2026? use the get_monthly_spending tool."

             }
        ],
        "tools" : tools,
        "stream" : False,
        "think" : False,
        "options" : {
            "temperature" : 0,
            "num_predict" : 200
        }

    },
    timeout = 180
)

response.raise_for_status()
result = response.json()

print("\n OLLAMA RESPONSE :")
print(result)

print("\n TOOL CALLS :")
print(result["message"].get("tool_calls",[]))




# testing actual too

from app.tools.registry import execute_tool

tool_calls  = result["message"].get("tool_calls",[])

for tool_call in tool_calls:

    function_info = tool_call["function"]
    tool_name = function_info["name"]
    arguments = function_info["arguments"]

    print("\n executing tool: ",tool_name)
    print(f"arguments : {arguments}")

    tool_result = execute_tool(tool_name , arguments)

    print("\n Data Base Result :")
    print(tool_result)



# Add the assistants original tool-call message

messages = [
    {
        "role"  : "user",
        "content" : "How much did i spend in December 2026?"


    },
    result["message"]
]

# sending the actual database result back to the model
messages.append(
    {
        "role" : "tool",
        "tool_name" : tool_name,
        "content" : json.dumps(tool_result)
    }
)

#asking the model to formulate its final answerr

final_response = requests.post(
    OLLAMA_URL , 
    json = {
        "model" : "qwen3:1.7b",
        "messages" : messages,
        "stream" : False,
        "think" : False,
        "options" : {
            "temperature" : 0,
            "num_perdict" : 150
        }
    },
    timeout = 180
)

final_response.raise_for_status()

answer = final_response.json()["message"]["content"]

print("\n Finnal agent answer")
print(answer)