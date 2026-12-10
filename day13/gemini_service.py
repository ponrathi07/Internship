
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

# System prompt
SYSTEM_PROMPT = """
You are SmartChat, a helpful AI assistant.

Instructions:
1. Give clear and simple answers.
2. Be polite and friendly.
3. Explain technical topics step by step.
4. Do not invent facts or provide misleading information.
5. If you do not know an answer, say so.
6. Protect the user's personal information.
"""

# Create Gemini client only when API key is available
client = genai.Client(api_key=API_KEY) if API_KEY else None


def prepare_history(history):
    contents = []

    for item in history[-10:]:
        role = item["role"]
        content = item["content"]

        if role == "assistant":
            role = "model"

        if role not in ("user", "model"):
            continue

        contents.append({
            "role": role,
            "parts": [{"text": content}]
        })

    return contents


# Normal Gemini response
def generate_reply(history):

    if client is None:
        return None

    contents = prepare_history(history)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.7,
            max_output_tokens=512
        )
    )

    return response.text or ""


# Streaming Gemini response
def stream_reply(history):

    if client is None:
        return

    contents = prepare_history(history)

    response_stream = client.models.generate_content_stream(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.7,
            max_output_tokens=512
        )
    )

    for chunk in response_stream:
        if chunk.text:
            yield chunk.text
