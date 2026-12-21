from pydantic import BaseModel, Field


class TaskStep(BaseModel):

    step_id: int

    title: str

    description: str

    tool: str

    expected_output: str


class TaskPlan(BaseModel):

    objective: str

    dependencies: list[str]

    files: list[str]

    steps: list[TaskStep]

    estimated_minutes: int = Field(ge=0)