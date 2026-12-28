from app.tools.transaction_tools import get_monthly_spending
from app.memory.memory_manager import(save_memory , get_memory  , update_memory , save_or_update_memory )
from app.memory.memory_service import process_memory_request

TOOL_REGISTRY = {
    "get_monthly_spending" : {
        "function" : get_monthly_spending,

        "description": (
            "Calculate the total amount of successful transactions "
            "for a given month and year."
        ),

        "parameters": {
            "type": "object",
            "properties": {
                "month": {
                    "type": "integer",
                    "description": "Month number from 1 to 12."
                },
                "year": {
                    "type": "integer",
                    "description": "Four-digit year."
                }
            },
            "required": ["month", "year"]
        }


    }
    ,
        

        "get_memory": {
        "function": get_memory,
        "description": (
            "Retrieve previously saved personal information from PostgreSQL. "
            "You MUST use this tool whenever the user asks about their "
            "monthly budget, financial goals, preferences, or other "
            "remembered information. For monthly budget, use "
            "memory_key='monthly_budget'."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "memory_key": {
                    "type": "string",
                    "description": "Exact key of the stored memory."
                }
            },
            "required": ["memory_key"]
        }
    },

    


    "process_memory_request": {
        "function": process_memory_request,
        "description": (
            "Save or update a personal memory when the user "
            "explicitly asks FinMind to remember something. "
            "The service performs extraction and validation."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "user_message": {
                    "type": "string"
                }
            },
            "required": ["user_message"]
        }
    }
}


def execute_tool(tool_name  , arguments):

    if tool_name not in TOOL_REGISTRY:

        raise ValueError(f"unknwon tool : {tool_name}")
    tool = TOOL_REGISTRY[tool_name]
    function = tool["function"]

    return function(**arguments)


if __name__ == "__main__" :

    print("\n Available tools:")

    for name in TOOL_REGISTRY:
        print("-" , name)