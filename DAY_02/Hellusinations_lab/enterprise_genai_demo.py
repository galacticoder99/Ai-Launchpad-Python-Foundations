
import os
from pathlib import Path
import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OpenAI API key missing in .env")

api_url = "https://openai.generative.engine.capgemini.com/v1/chat/completions"
model = os.getenv("OPENAI_MODEL", "openai.gpt-5.6-sol")


# STEP 1: RETRIEVAL
def retrieve_document(filename):
    path = Path(__file__).resolve().parent / filename

    if not path.exists():
        raise FileNotFoundError(f"{filename} not found")

    return path.read_text(encoding="utf-8")


# STEP 2: MODEL API
def ask_model(context, question):
    prompt = f"""
    Answer using ONLY the company policy below.
    If the answer is unavailable, say so.

    COMPANY POLICY:
    {context}

    EMPLOYEE QUESTION:
    {question}
    """

    response = requests.post(
        api_url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
        },
        timeout=120,
    )
    response.raise_for_status()

    try:
        result = response.json()
    except requests.exceptions.JSONDecodeError as exc:
        raise RuntimeError(
            f"API returned a non-JSON response (HTTP {response.status_code})."
        ) from exc

    choices = result.get("choices")
    if not choices or not isinstance(choices[0].get("message", {}).get("content"), str):
        raise RuntimeError("API response did not contain a text answer.")

    return choices[0]["message"]["content"] or "No response returned."


# STEP 3: ORCHESTRATION
def run_assistant(question):
    print("\n[1] Retrieving company document...")
    context = retrieve_document("leave_policy.txt")

    print("[2] Sending question and context to the model API...")
    answer = ask_model(context, question)

    print("[3] Returning final answer...")
    return answer


# APPLICATION
def main():
    question = "How many annual leave days do employees receive?"

    try:
        result = run_assistant(question)
    except requests.exceptions.RequestException as exc:
        raise SystemExit(f"API request failed: {exc}") from exc
    except RuntimeError as exc:
        raise SystemExit(f"API response error: {exc}") from exc

    print("\n--- FINAL ANSWER ---")
    print(result)


if __name__ == "__main__":
    main()
