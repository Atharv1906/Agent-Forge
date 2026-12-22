import streamlit as st

from agents.planner_agent import generate_plan
from agents.executor_agent import execute_task
from tools.file_tools import list_files, read_file

st.set_page_config(
    page_title="AgentForge",
    layout="wide"
)

st.title("AgentForge AI Workspace")

mode = st.sidebar.radio(
    "Select Agent",
    ["Planner Agent", "Executor Agent"]
)

task = st.text_area("Enter your task")

if st.button("Run Agent"):

    if not task.strip():
        st.warning("Please enter a task.")

    else:

        try:

            with st.spinner("Agent is working..."):

                if mode == "Planner Agent":

                    st.session_state["plan"] = (
                        generate_plan(task)
                    )

                else:

                    st.session_state["execution"] = (
                        execute_task(task)
                    )

        except Exception as error:

            st.error(str(error))


if mode == "Planner Agent":

    if "plan" in st.session_state:

        plan = st.session_state["plan"]

        st.subheader("Generated Plan")

        st.json(plan.model_dump())


else:

    if "execution" in st.session_state:

        result = st.session_state["execution"]

        st.subheader("Execution Metrics")

        col1, col2 = st.columns(2)

        col1.metric(
            "Tool Calls",
            sum(
                event["type"] == "tool_call"
                for event in result["history"]
            )
        )

        col2.metric(
            "Workspace Files",
            len(list_files())
        )

        st.subheader("Agent Execution History")

        for index, event in enumerate(
            result["history"], start=1
        ):

            with st.expander(
                f"{index}. {event['type']} - {event['tool']}"
            ):

                st.json(event)

        st.subheader("Final Response")

        st.markdown(result["response"])


st.sidebar.divider()

st.sidebar.subheader("Workspace Files")

files = list_files()

if files:

    selected_file = st.sidebar.selectbox(
        "Select file",
        files
    )

    st.subheader(f"File: {selected_file}")

    st.code(read_file(selected_file))

else:

    st.sidebar.info("Workspace is empty")