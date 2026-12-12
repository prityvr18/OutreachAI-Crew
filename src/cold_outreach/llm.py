
import os
from dotenv import load_dotenv
from crewai import LLM

# Load environment variables from .env
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Validate API key before creating the LLM
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")


def create_llm(temperature: float = 0.2):
    return LLM(
        model="gemini/gemini-3.5-flash-lite",
        api_key=GEMINI_API_KEY,
        temperature=temperature,
        max_output_tokens=4000,
    )