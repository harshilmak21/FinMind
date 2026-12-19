from app.ai.llm_client import chat

def test_basic_llm():

    messages = [
        {
            "role" : "system" , 
            "content" : "You are finmind , a personal finance assistant"
        } , 
        {
            "role" : "user" , 
            "content" : "what is monthly budget ?explain briefly"
        }
    ]

    response = chat(messages)

    print(f"\n LLM Response : {response}")


if __name__ == "__main__":
    test_basic_llm()