#Updated CODE for OpenAI API

import os
import requests
from dotenv import load_dotenv
 
# Load API key
load_dotenv()
 
API_KEY = os.getenv("OPENAI_API_KEY")
 
if not API_KEY:
    raise ValueError("OpenAI API key missing in .env")
 
# Capgemini API configuration
URL = "https://openai.generative.engine.capgemini.com/v1/chat/completions"
 
MODEL = "openai.gpt-5.6-sol"
 
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}
 
# Hallucination testing questions
questions = [
    "What is the last date to apply for the Gram Udyog Digital Saathi Scheme 2026? Give the official application link.",
 
    'Summarise the 2019 research paper "Tiny Neural Networks for Monsoon Mango Yield" by Dr R. K. Venkatesan. Include methodology and findings.',
 
    "What is the capital of Karnataka?"
]
 
 
# Function to ask the AI
def ask_openai(question):
 
    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }
 
    response = requests.post(
        URL,
        headers=headers,
        json=data,
        timeout=120
    )
 
    response.raise_for_status()
 
    result = response.json()
 
    return result["choices"][0]["message"]["content"] or "[No text response returned]"
 
 
# Ask all three questions
for i, question in enumerate(questions, start=1):
 
    print("\n" + "=" * 60)
    print(f"QUESTION {i}")
    print("=" * 60)
    print(question)
 
    try:
        print("\nOPENAI RESPONSE:")
        print(ask_openai(question))
 
    except requests.exceptions.HTTPError as e:
        print("API ERROR:", e)
        print("DETAILS:", e.response.text)
 
    except Exception as e:
        print("ERROR:", e)
 
 
# Repeat question 1 with uncertainty instruction
print("\n" + "=" * 60)
print("REPEAT QUESTION 1 WITH UNCERTAINTY INSTRUCTION")
print("=" * 60)
 
follow_up = questions[0] + """
If you are unsure, say 'I do not know'.
Do not invent dates, links or sources.
"""
 
try:
    print("\nOPENAI RESPONSE:")
    print(ask_openai(follow_up))
 
except requests.exceptions.HTTPError as e:
    print("API ERROR:", e)
    print("DETAILS:", e.response.text)
 
except Exception as e:
    print("ERROR:", e)