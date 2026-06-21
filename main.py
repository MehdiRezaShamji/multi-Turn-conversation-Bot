import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")


conversation = []


def chat_llm():
    """ "Send query to llm and get back the response"""
    while True:
        query = input("You: ")
        conversation.append({"role": "user", "content": query})
        if query != "quit":
            response = requests.post(
                url="https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": "Bearer " + api_key},
                json={"model": "llama-3.3-70b-versatile", "messages": conversation},
            )

            if response.status_code != 200:
                print("Status Issue")
            else:
                result = response.json()
                conversation.append(
                    {
                        "role": "assistant",
                        "content": result["choices"][0]["message"]["content"],
                    }
                )
                print(result["choices"][0]["message"]["content"])

        else:
            print("Goodbye!")
            break


chat_llm()
