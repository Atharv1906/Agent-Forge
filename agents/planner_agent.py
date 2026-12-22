
from agents.config import create_client
from google.genai import types

from schemas.task_schema import TaskPlan



def generate_plan(task: str) -> TaskPlan:

    if not task.strip():
        raise ValueError('Please enter a task.')
    client, model = create_client()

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

    with client:
        response = client.models.generate_content(
            model=model,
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