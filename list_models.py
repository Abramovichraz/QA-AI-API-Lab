"""List Gemini models when a local API key is configured."""

import os

from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("GEMINI_API_KEY is not set. Add it to .env to list Gemini models.")
    raise SystemExit(0)

import google.generativeai as genai

genai.configure(api_key=api_key)

print("Listing Gemini models that support content generation:")
try:
    for model in genai.list_models():
        if "generateContent" in model.supported_generation_methods:
            print(f"- {model.name}")
except Exception as error:
    print(f"Unable to list Gemini models: {error}")
