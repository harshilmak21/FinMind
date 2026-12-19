from app.tools.transaction_tools import get_monthly_spending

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
}


def execute_tool(tool_name  , arguments):

    if tool_name not in TOOL_REGISTRY:

        raise ValueError(f"unknwon tool : {tool_name}")
    tool = TOOL_REGISTRY[tool_name]
    function = tool["function"]

    return function(**arguments)