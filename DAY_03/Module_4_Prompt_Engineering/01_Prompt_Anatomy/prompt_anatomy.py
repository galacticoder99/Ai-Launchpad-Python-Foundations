import os
from pathlib import Path
from dotenv import load_dotenv

from google import genai
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

PROVIDER = os.getenv("AI_PROVIDER", "openai").strip().lower()
OPENAI_BASE_URL = os.getenv(
    "OPENAI_BASE_URL",
    "https://openai.generative.engine.capgemini.com/v1",
)


def ask_ai(prompt):

    if PROVIDER == "gemini":

        api_key = os.getenv("GEMINI_API_KEY")
        model = os.getenv("GEMINI_MODEL")

        if not api_key or not model:
            raise ValueError("Check GEMINI_API_KEY and GEMINI_MODEL in .env")

        client = genai.Client(api_key=api_key)

        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )
            return response.text or "No response returned."

        finally:
            client.close()

    elif PROVIDER == "openai":

        api_key = os.getenv("OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL")

        if not api_key or not model:
            raise ValueError("Check OPENAI_API_KEY and OPENAI_MODEL in .env")

        with OpenAI(api_key=api_key, base_url=OPENAI_BASE_URL) as client:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
            )

        if not response.choices:
            return "No response returned."
        return response.choices[0].message.content or "No response returned."

    else:
        raise ValueError(
            "AI_PROVIDER must be 'gemini' or 'openai'"
        )


# PROMPT 1: VAGUE PROMPT

vague_prompt = """
Explain phishing attacks.
"""


# PROMPT 2: STRUCTURED PROMPT

structured_prompt = """
ROLE:
Act as an experienced cybersecurity trainer.

CONTEXT:
You are teaching first-year engineering students
who have basic computer knowledge.

TASK:
Explain what phishing attacks are and how they work.

CONSTRAINTS:
Use simple English.
Avoid complicated technical terminology.
Keep the explanation under 200 words.

OUTPUT FORMAT:
1. Definition
2. How it works
3. One real-world-style example
4. Three prevention tips
"""


print("=" * 55)
print("PROMPT ANATOMY DEMONSTRATION")
print("Provider:", PROVIDER.upper())
print("=" * 55)

print("\n[1] VAGUE PROMPT")
print("-" * 55)

print(ask_ai(vague_prompt))

print("\n[2] STRUCTURED PROMPT")
print("-" * 55)

print(ask_ai(structured_prompt))

print("\nDemonstration completed.")
