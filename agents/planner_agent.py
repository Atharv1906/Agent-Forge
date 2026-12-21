import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from schemas.task_schema import TaskPlan

load_dotenv()

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)


def generate_plan(task: str) -> TaskPlan:

    prompt = f"""
    You are an expert software engineering planner.

    Break the user's task into small,
    executable implementation steps.

    Identify:
    - Objective
    - Dependencies
    - Required files
    - Implementation steps
    - Suggested tools
    - Expected outputs
    - Estimated completion time

    User task: {task}
    """

    response = client.models.generate_content(
        model=os.environ["GEMINI_MODEL"],
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TaskPlan,
            temperature=0.2
        )
    )

    if not response.text:
        raise ValueError("No plan generated")

    return TaskPlan.model_validate_json(
        response.text
    )