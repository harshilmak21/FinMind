from app.memory.memory_extractor import extract_memory

messages = [
    "Remember that my monthly budget is 5000 rupees.",
    "What is 15 percent of 500?",
    "Remember that I want to reduce unnecessary spending."
]


if __name__ == "__main__":

    for message in messages:
        print("\n USer :" , message)

        result = extract_memory(message)
        print(f"Extraction : {result}")