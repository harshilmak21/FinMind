from app.memory.memory_extractor import extract_memory
from app.memory.memory_manager import save_or_update_memory

def process_memory_request(user_message):

    extraction = extract_memory(user_message)

    if not extraction["success"]:
        return extraction

    if not extraction["should_remember"]:
        return {
            "success" : True , 
            "saved" : False ,
            "reason" : extraction.get("reason"  , "")
        }

    candidate = extraction["candidate"]

    result = save_or_update_memory(
        memory_key=candidate["memory_key"],
        memory_value=candidate["memory_value"],
        memory_type=candidate["memory_type"],
        source="user_confirmed"
    )

    return {
        "success" : result.get("success" , False),
        "saved" : result.get("success" , False),
        "memory" : result
    }