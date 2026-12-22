"""Load configuration when an agent runs, so the dashboard can start without keys."""
import os
from pathlib import Path

from dotenv import find_dotenv, load_dotenv
from google import genai


def create_client():
    project_env = Path(__file__).resolve().parent.parent / '.env'
    load_dotenv(project_env if project_env.is_file() else find_dotenv())
    key = os.getenv('GEMINI_API_KEY', '').strip()
    model = os.getenv('GEMINI_MODEL', '').strip()
    if not key or not model:
        raise ValueError('Set GEMINI_API_KEY and GEMINI_MODEL in .env before running an agent.')
    return genai.Client(api_key=key), model
