import os

from ollama import Client, ResponseError
from httpx import TimeoutException

try:
    query = input("Enter your query: ").strip()
except EOFError:
    query = ""

if not query:
    print("Query cannot be empty.")
else:
    try:
        ollama_host = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
        client = Client(host=ollama_host)
        response = client.chat(model="gemma4", messages=[
            {
                "role": "user",
                "content": query,
            },
        ])
        print(response.message.content)
    except ConnectionError:
        print("Cannot connect to Ollama. Check OLLAMA_HOST and confirm the server is running.")
    except TimeoutException:
        print("Ollama timed out. Check the running model and try again.")
    except ResponseError as error:
        print(f"Ollama error: {error}")