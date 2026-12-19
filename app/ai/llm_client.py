import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "gemma3:4b"

def chat(messages , temperature = 0.2 , output_format = None):

     """
    Send conversation messages to the local LLM.

    messages example:
    [
        {"role": "system", "content": "You are a finance assistant."},
        {"role": "user", "content": "Explain budgeting."}
    ]
    """

     payload = {
          "model" : MODEL_NAME,
          "messages" : messages , 
          "stream" : False ,   # tells ollama to return complete response instead of sending it incrementally
          "option" : {
               "temperature" : temperature # degree of varied responses
          }

     }

     if output_format is not None:
          payload["format"] = output_format

     try :
          response = requests.post(
               OLLAMA_URL , 
               json = payload , 
               timeout=180
          )

          response.raise_for_status()
          result = response.json()
          return result["message"]["content"]

     except requests.exceptions.ConnectionError as error:
          raise RuntimeError(
               "Cannot connect to Ollama"
               "Make sure Ollama is running"
          ) from error

     except requests.exceptions.Timeout as error:
          raise RuntimeError(
               "Ollama request timed out"
          ) from error

     except requests.exceptions.RequestException as error:
          raise RuntimeError(
               f"ollama API error : {error}"
          )  from error

if __name__ == "__main__":

     messages = [
          {
               "role" : "System" , 
               "content" : "you are Finmind , a helpful personal finance assistant"
          } , 
          {
               "role" : "user" , 
               "content" : "Explain the 50/30/20 budgeting rule"
          }
     ]
     answer = chat(messages)
     print("\nFinMind:")
     print(answer)