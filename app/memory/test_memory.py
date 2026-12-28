from app.memory.memory_manager import (
    save_memory , get_memory , 
    update_memory , delete_memory
)


if __name__ == "__main__":

    print("\n save memory ::: ")

    result = save_memory(
        memory_key="monthly_budget", 
        memory_value= "4500",
        memory_type="budget",
        source = "user_confirmed"
    )
    print(result)

    print("\n Get Memory ::: ")
    result = get_memory("monthly_budget")
    print(result)

    print("\n Update Memory ::: ")
    result = update_memory("monthly_budget","4000")
    print(result)

    print("\n GEt Updated Memory :::")
    result = get_memory("monthly_budget")
    print(result)


    print("\n Delete Memory ::: ")
    result = delete_memory("monthly_budget")
    print(result)