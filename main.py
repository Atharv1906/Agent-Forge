# from agents.basic_agent import run_agent

# task = input("Enter your task: ")

# result = run_agent(task)

# print("\nAgent Result:\n")
# print(result)

from agents.planner_agent import generate_plan

task = input("Enter your task: ")

plan = generate_plan(task)

print("\nGenerated Plan:\n")

print(plan.model_dump_json(indent=4))