from app.memory.memory_service import process_memory_request
from app.memory.memory_manager import get_memory


if __name__ == "__main__":

    print("\n--- FIRST REQUEST ---")

    result = process_memory_request(
        "Remember that my monthly budget is 5000 rupees."
    )
    print(result)

    print("\n--- UPDATED REQUEST ---")

    result = process_memory_request(
        "Remember that my monthly budget is 6000 rupees."
    )
    print(result)

    print("\n--- VERIFY DATABASE ---")

    memory = get_memory("monthly_budget")
    print(memory)
