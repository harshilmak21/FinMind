import json

from app.ai.llm_client import chat

CATEGORIES = [
    "Food & Dining",
    "Groceries",
    "Transport",
    "Smoking",
    "Shopping",
    "Healthcare",
    "Bills",
    "Entertainment",
    "Transfers",
    "Uncategorized"
]


TRANSACTION_SCHEMA = {
    "type": "object",
    "properties": {
        "category": {
            "type": "string",
            "enum": CATEGORIES
        },
        "confidence": {
            "type": "number"
        },
        "reason": {
            "type": "string"
        }
    },
    "required": [
        "category",
        "confidence",
        "reason"
    ]
}


def categorize_transaction(payee, amount):

    messages = [
        {
            "role": "system",
            "content": """
    You are FinMind's transaction categorization assistant.

    Classify transactions only when sufficient evidence exists.

    Rules:
    1. Never infer merchant identity from transaction amount.
    2. A person's name alone is insufficient evidence.
    3. Never assume an unknown payee sells cigarettes.
    4. If evidence is insufficient, return Uncategorized.
    5. Use only the provided categories.
    6. Confidence must represent your estimated certainty.
    """
            },
            {
                "role": "user",
                "content": f"""
    Categorize this transaction.

    Payee: {payee}
    Amount: {amount} INR

    Return a structured classification.
    """
        }
    ]

    raw_response = chat(
        messages , 
        temperature = 0,
        output_format=TRANSACTION_SCHEMA
    )

    try :

        result = json.loads(raw_response)

    except json.JSONDecodeError as error:
        raise ValueError("LLM return invalid JSON") from error


    if result["category"] not in CATEGORIES:
        raise ValueError("Invalid Category")

    confidence = result["confidence"]

    if not isinstance(confidence , (int , float)) or not 0 <= confidence <=1:
        raise ValueError("invalid Confidence")

    return result

if __name__ == "__main__":

    result = categorize_transaction(payee = "ASHOK PA" , amount = 30)

    print(json.dumps(result , indent = 4))