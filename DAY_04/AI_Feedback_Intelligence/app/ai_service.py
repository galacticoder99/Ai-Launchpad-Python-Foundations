import json
from typing import TypedDict

from openai import OpenAI, OpenAIError

from app.config import OPENAI_API_KEY, OPENAI_BASE_URL, OPENAI_MODEL


class FeedbackAnalysis(TypedDict):
    sentiment: str
    positive_points: list[str]
    negative_points: list[str]
    suggested_improvement: str


class AIServiceError(RuntimeError):
    pass


def generate_summary(feedback: str) -> FeedbackAnalysis:
    if not OPENAI_API_KEY:
        raise AIServiceError("OPENAI_API_KEY is missing from the project .env file.")
    if not OPENAI_MODEL:
        raise AIServiceError("OPENAI_MODEL is missing from the project .env file.")

    prompt = f"""
You are a customer experience analyst. Analyze only the customer feedback below.
Do not invent facts or reverse the meaning of any statement. Include a positive
point only when the customer explicitly says something is good; include a
negative point only when the customer explicitly says something is bad. For
example, "the battery drains quickly" is negative, never positive. Do not infer
overall product quality from a complaint about delivery or packaging. Set
sentiment to "mixed" when the feedback contains both positive and negative
statements. Return exactly one valid JSON object, without Markdown, using this
schema:
{{
  "sentiment": "positive, negative, mixed, or neutral",
  "positive_points": ["brief point"],
  "negative_points": ["brief point"],
  "suggested_improvement": "one practical suggestion"
}}

Customer feedback:
{feedback}
"""

    try:
        with OpenAI(
            api_key=OPENAI_API_KEY,
            base_url=OPENAI_BASE_URL,
        ) as client:
            response = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[{"role": "user", "content": prompt}],
            )
    except OpenAIError as error:
        raise AIServiceError(
            "The OpenAI API request failed. Check the API credentials, model, "
            "and endpoint configuration."
        ) from error

    if not response.choices or not response.choices[0].message.content:
        raise AIServiceError("The OpenAI API returned an empty analysis.")

    content = response.choices[0].message.content.strip()
    if content.startswith("```"):
        lines = content.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        content = "\n".join(lines).strip()

    try:
        result = json.loads(content)
    except json.JSONDecodeError as error:
        raise AIServiceError("The OpenAI API did not return valid JSON.") from error

    if not isinstance(result, dict):
        raise AIServiceError("The OpenAI API response must be a JSON object.")

    sentiment = result.get("sentiment")
    positive_points = result.get("positive_points")
    negative_points = result.get("negative_points")
    suggested_improvement = result.get("suggested_improvement")

    if not isinstance(sentiment, str) or sentiment.lower() not in {
        "positive",
        "negative",
        "mixed",
        "neutral",
    }:
        raise AIServiceError("The OpenAI API returned an invalid sentiment.")
    if not isinstance(positive_points, list) or not all(
        isinstance(point, str) for point in positive_points
    ):
        raise AIServiceError("The OpenAI API returned invalid positive points.")
    if not isinstance(negative_points, list) or not all(
        isinstance(point, str) for point in negative_points
    ):
        raise AIServiceError("The OpenAI API returned invalid negative points.")
    if not isinstance(suggested_improvement, str):
        raise AIServiceError("The OpenAI API returned an invalid improvement.")

    return {
        "sentiment": sentiment.lower(),
        "positive_points": positive_points,
        "negative_points": negative_points,
        "suggested_improvement": suggested_improvement,
    }
