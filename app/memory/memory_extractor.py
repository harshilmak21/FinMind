import json

from app.ai.llm_client import chat
from app.memory.memory_policy import validate_memory_candidate
from app.memory.memory_policy import has_memory_intent


MEMORY_SCHEMA = {
    "type": "object",
    "properties": {
        "should_remember": {
            "type": "boolean"
        },
        "memory_key": {
            "type": "string"
        },
        "memory_value": {
            "type": "string"
        },
        "memory_type": {
            "type": "string",
            "enum": [
                "budget",
                "financial_goal",
                "preference",
                "merchant_knowledge"
            ]
        },
        "reason": {
            "type": "string"
        }
    },
    "required": [
        "should_remember",
        "memory_key",
        "memory_value",
        "memory_type",
        "reason"
    ]
}


def extract_memory(user_message):

    #checking explicit user permissions

    if not has_memory_intent(user_message):
        return {
            "success" : True , 
            "should_remember" : False ,
            "reason" : "user did not explicitly request memory storage."
        }

    system_prompt = """
    You are a memory extraction component for FinMind.

Extract only information that the user explicitly asks
FinMind to remember.

Rules:

1. Only extract information when the user explicitly
   requests remembering or saving it.

2. Never save calculations, ordinary questions,
   temporary events or casual conversation.

3. For monthly budgets:
   memory_key = monthly_budget
   memory_type = budget

4. For financial goals:
   memory_key = financial_goal
   memory_type = financial_goal

5. For user preferences:
   Use a descriptive memory key.
   memory_type = preference

6. Never classify a financial goal as a preference.

7. Never invent information.

8. Preserve the actual meaning of the user's message.

9. If the user does not explicitly request memory storage,
   should_remember must be false.

Return structured JSON only.
    """

    messages = [
        {
            "role" : "system" , 
            "content" : system_prompt
        },

        {
            "role" : "user" , 
            "content" : user_message
        }
    ]

    response = chat(
        messages ,
        temperature = 0,
        output_format = MEMORY_SCHEMA
    )

    try:
        candidate = json.loads(response)

    except json.JSONDecodeError:

        return {
            "success" : False , 
            "error" : "LLM returned invalid JSON."
        }

    if not candidate.get("should_remember" , False):

        return {
            "success" : True , 
            "should_remember" : False , 
            "reason" : candidate.get("reason" , "")

        }

    # Enforce canonical key and preserve the user's actual goal.
    if candidate.get("memory_type") == "financial_goal":
    
            candidate["memory_key"] = "financial_goal"
    
            message = user_message.strip()
    
            prefix = "remember that"
    
            if message.lower().startswith(prefix):
                original_goal = message[len(prefix):].strip()
    
                candidate["memory_value"] = original_goal

    validation = validate_memory_candidate(candidate)

    if not validation["valid"]:
        return {
            "success" : False , 
            "error" : validation["reason"]
        }

    return {
        "success" : True ,
        "should_remember" : True ,
        "candidate" : candidate
    }

    
