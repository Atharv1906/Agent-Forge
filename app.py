import streamlit as st

from agents.planner_agent import generate_plan

st.set_page_config(
    page_title="AgentForge",
    layout="wide"
)

st.title("AgentForge AI Workspace")

task = st.text_area("Enter your task")

if st.button("Generate Plan"):

    if not task.strip():

        st.warning("Please enter a task.")

    else:

        try:

            with st.spinner("Planner Agent is working..."):
                plan = generate_plan(task)

            st.success("Plan generated successfully")

            st.subheader("Objective")
            st.write(plan.objective)

            col1, col2, col3 = st.columns(3)

            col1.metric("Steps", len(plan.steps))

            col2.metric("Files", len(plan.files))

            col3.metric(
                "Estimated Time",
                f"{plan.estimated_minutes} min"
            )

            st.subheader("Dependencies")

            for dependency in plan.dependencies:
                st.code(dependency)

            st.subheader("Implementation Steps")

            for step in plan.steps:

                with st.expander(
                    f"Step {step.step_id}: {step.title}"
                ):

                    st.write(step.description)

                    st.write("Tool:", step.tool)

                    st.write(
                        "Expected Output:",
                        step.expected_output
                    )

            st.subheader("Raw Structured Output")

            st.json(plan.model_dump())

        except Exception as e:

            st.error(str(e))