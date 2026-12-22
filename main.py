import json

from agents.executor_agent import execute_task

task = input("Enter your task: ")

result = execute_task(task)

print("\nExecution History:\n")

print(
    json.dumps(
        result["history"],
        indent=4,
        default=str
    )
)

print("\nFinal Response:\n")

print(result["response"])