
import os
import json

from pathlib import Path
from dotenv import load_dotenv
from google import genai
from openai import OpenAI


# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

PROVIDER = os.getenv("AI_PROVIDER", "openai").strip().lower()
OPENAI_BASE_URL = os.getenv(
    "OPENAI_BASE_URL",
    "https://openai.generative.engine.capgemini.com/v1",
)


# --------------------------------------------------
# 2. AI PROVIDER FUNCTION
# --------------------------------------------------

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

            return response.text or ""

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
            return ""
        return response.choices[0].message.content or ""

    else:
        raise ValueError("AI_PROVIDER must be gemini or openai")


# --------------------------------------------------
# 3. INPUT DATA
# --------------------------------------------------

employee_text = """
Anita from Pune joined the company today.
She works in the Data Analytics department.
Her experience is 3 years.
"""


# --------------------------------------------------
# 4. CREATE THE PROMPT
# --------------------------------------------------

prompt = f"""
Extract the following information from the employee text:

1. name
2. city
3. department
4. experience_years

Return ONLY valid JSON.

Use these exact keys:
name, city, department, experience_years

Do not add markdown formatting or explanations.

If any information is missing, use null.

EMPLOYEE TEXT:
{employee_text}
"""


# --------------------------------------------------
# 5. SEND PROMPT TO AI
# --------------------------------------------------

print("=" * 60)
print("STRUCTURED OUTPUT - JSON DEMONSTRATION")
print("Provider:", PROVIDER.upper())
print("=" * 60)

print("\nSending prompt to AI...")

reply = ask_ai(prompt)


# --------------------------------------------------
# 6. DISPLAY RAW AI RESPONSE
# --------------------------------------------------

print("\nRAW AI RESPONSE")
print("-" * 60)

print(reply)


# --------------------------------------------------
# 7. VALIDATE AND CONVERT JSON
# --------------------------------------------------

print("\nVALIDATING JSON")
print("-" * 60)

try:

    # Remove optional Markdown code fences
    cleaned_reply = reply.strip()

    if cleaned_reply.startswith("```"):
        lines = cleaned_reply.splitlines()

        if lines[-1].strip() == "```":
            lines = lines[1:-1]
        else:
            lines = lines[1:]

        if lines and lines[0].strip().lower() == "json":
            lines = lines[1:]

        cleaned_reply = "\n".join(lines)

    # Convert JSON text into Python dictionary
    data = json.loads(cleaned_reply)

    # Check required fields
    required_keys = [
        "name",
        "city",
        "department",
        "experience_years"
    ]

    missing_keys = [
        key for key in required_keys if key not in data
    ]

    if missing_keys:
        raise KeyError(f"Missing fields: {missing_keys}")

    print("JSON validation successful!")

    # --------------------------------------------------
    # 8. DISPLAY EXTRACTED INFORMATION
    # --------------------------------------------------

    print("\nEXTRACTED EMPLOYEE INFORMATION")
    print("-" * 60)

    for key in required_keys:
        print(f"{key}: {data[key]}")

    # --------------------------------------------------
    # 9. SAVE JSON FILE
    # --------------------------------------------------

    # Locate the project root from this script's location
    project_root = Path(__file__).resolve().parents[2]

    output_folder = project_root / "outputs"

    # Create outputs folder if it does not exist
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "extracted_employee.json"

    # Save formatted JSON
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("\nJSON FILE SAVED SUCCESSFULLY!")
    print("-" * 60)
    print(output_file)

except json.JSONDecodeError as error:

    print("Invalid JSON returned by AI.")
    print("Error:", error)

except KeyError as error:

    print("JSON is missing a required field.")
    print("Error:", error)


print("\nDemonstration completed.")
