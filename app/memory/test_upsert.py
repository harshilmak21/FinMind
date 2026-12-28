from app.memory.memory_manager import (
    save_or_update_memory,
    get_memory
)


if __name__ == "__main__":

    print("\n FIRST SAVE ")

    result  = save_or_update_memory(
        memory_key="monthly_budget",
        memory_value="4500",
        memory_type="budget",
        source="user_confirmed"
    )

    print(result)

    print("\n  SECOND SAVE ")

    result = save_or_update_memory(
        memory_key="monthly_budget",
        memory_value="5000",
        memory_type="budget",
        source="user_confirmed"
    )

    print(result)


    print("\n  RETRIEVE FINAL MEMORY ---")

    result = get_memory("monthly_budget")

    print(result)