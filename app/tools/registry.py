from app.tools.transaction_tools import get_monthly_spending
from app.memory.memory_manager import(save_memory , get_memory  , update_memory , save_or_update_memory )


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
        "save_memory": {
        "function": save_memory,
        "description": (
            "Save a user-provided fact or preference into long-term memory. "
            "Only use when the user explicitly asks FinMind to remember something."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "memory_key": {
                    "type": "string",
                    "description": "A short, consistent identifier for the memory."
                },
                "memory_value": {
                    "type": "string",
                    "description": "The information to remember."
                },
                "memory_type": {
                    "type": "string",
                    "description": "The category, such as budget, goal or preference."
                },
                "source": {
                    "type": "string",
                    "description": "Use user_confirmed for explicitly provided information."
                }
            },
            "required": [
                "memory_key",
                "memory_value",
                "memory_type"
            ]
        }
    },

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

    "update_memory": {
        "function": update_memory,
        "description": (
            "Update an existing long-term memory when the user explicitly "
            "provides a replacement value."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "memory_key": {
                    "type": "string"
                },
                "new_value": {
                    "type": "string"
                }
            },
            "required": ["memory_key", "new_value"]
        }
    },

        "save_or_update_memory": {
        "function": save_or_update_memory,
        "description": (
            "Create a new long-term memory or update an existing one. "
            "Use only when the user explicitly asks to remember information "
            "or explicitly changes a previously remembered fact."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "memory_key": {
                    "type": "string"
                },
                "memory_value": {
                    "type": "string"
                },
                "memory_type": {
                    "type": "string"
                },
                "source": {
                    "type": "string"
                }
            },
            "required": [
                "memory_key",
                "memory_value",
                "memory_type"
            ]
        }
    }
}


def execute_tool(tool_name  , arguments):

    if tool_name not in TOOL_REGISTRY:

        raise ValueError(f"unknwon tool : {tool_name}")
    tool = TOOL_REGISTRY[tool_name]
    function = tool["function"]

    return function(**arguments)