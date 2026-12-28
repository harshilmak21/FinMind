ALLOWED_MEMORY_TYPES = {
    "budget" ,
    "financial_goal" , 
    "preference" , 
    "merchant_knowledge"
}


def validate_memory_candidate(candidate):

    if not isinstance(candidate , dict) :
        return {
            "valid" : False ,
            "reason" : "Memory candidate must be a dictionary."
        }

    required_fields = [
        "memory_key" , 
        "memory_value" , 
        "memory_type"
    ]

    for field in required_fields:
        if field not in candidate:

            return {
                "valid" : False , 
                "reason" : f"Missing field : {field}"
            }

        if not isinstance(candidate[field] , str) :

            return {
                "valid" : False,
                "reason" : f"{field} must be a string."
            }

        if not candidate[field].strip():

            return {
                "valid" : False , 
                "reason" : f"{field} cannot be empty."
            }

        if candidate["memory_type"] not in ALLOWED_MEMORY_TYPES:
            return {
                "valid" : False , 
                "reason" : "Unsuppprted memory type."
            }

        if len(candidate["memory_key"]) > 150:
            return {
                "valid" : False ,
                "reason " : "memory Key is too Long."
            }

        return {
            "valid" : True ,
            "reason" : "Memory candidate is valid"
        }

    if candidate["memory_type"] == "budget":

        if candidate["memory_key"] != "monthly_budget":
            return {
                "valid" : False , 
                "reason" : "Budget memories must use monthly_budget."
            }

    if candidate["memory_type"] == "financial_goal":
        if candidate["memory_key"] != "financial_goal":

            return {
                "valid" : False ,
                "reason" : "Financial goals must use financial_goal."
            }

def has_memory_intent(user_message) :

    message = user_message.lower().strip()

    memory_phrases = [
         "remember that",
        "remember this",
        "remember my",
        "save this",
        "save that",
        "store this",
        "store that",
        "keep in mind",
        "don't forget",
        "do not forget"
    ]

    return any(
        phrase in message
        for phrase in memory_phrases
    )
