from app.memory.memory_policy import validate_memory_candidate

valid_candidate = {
    "memory_key" : "monthly_budget" ,
    "memory_value" : "5000",
    "memory_type" : "budget"
}

invalid_candidate = {
    "memory_key": "monthly_budget",
    "memory_value": "5000",
    "memory_type": "unknown"
}

print("\n--- VALID CANDIDATE ---")
print(validate_memory_candidate(valid_candidate))

print("\n--- INVALID CANDIDATE ---")
print(validate_memory_candidate(invalid_candidate))
