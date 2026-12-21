import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)


def run_agent(task: str) -> str:

    prompt = f"""
    You are a software engineering assistant.

    Analyze the given task.

    Return:
    1. Objective
    2. Implementation plan
    3. Required tools
    4. Expected result

    Task: {task}
    """

    response = client.models.generate_content(
        model=os.environ["GEMINI_MODEL"],
        contents=prompt
    )

    return response.text or "No response generated."