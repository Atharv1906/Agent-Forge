# AgentForge

A Python + Gemini + Streamlit learning workspace, aligned with Phase 3 (tool calling) of the shared **AI Agent Project** conversation.

## Run on Windows PowerShell

The existing virtual environment already contains the required libraries. For a fresh checkout:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

If the exported dependency pins are unavailable on your machine, the four direct dependencies are sufficient:

```powershell
.\.venv\Scripts\python.exe -m pip install google-genai python-dotenv pydantic streamlit
```

Set `GEMINI_API_KEY` and `GEMINI_MODEL` in a project `.env` (see `.env.example`). Use a model available to your Gemini account. Existing environment variables take precedence; if there is no project `.env`, the original parent-directory dotenv lookup remains supported. Never commit credentials.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open http://localhost:8501. Choose **Planner Agent** for a validated implementation plan or **Executor Agent** for real file operations. The dashboard retains results across interactions, shows tool arguments/results, previews workspace files, and downloads results as JSON.

Example executor task:

> Create calculator.py with addition, subtraction, multiplication and division functions. Read it back to verify the contents, then list workspace files.

Terminal usage:

```powershell
.\.venv\Scripts\python.exe main.py --mode executor --task 'Create hello_windows.py with a Windows greeting, then read it back.'
.\.venv\Scripts\python.exe main.py --mode planner --task 'Plan a FastAPI application with Redis caching.'
.\.venv\Scripts\python.exe -m unittest discover -v
```

## How it works

`agents/config.py` loads Gemini configuration when an agent runs. The planner validates JSON against `TaskPlan`. The executor exposes `tools/registry.py` functions to Gemini and uses the SDK automatic function-calling loop with a ten-round-trip limit. Function calls and tool results are shown as execution history; this is observable activity, not private model reasoning.

Files live in `workspace/`, created on demand. Tools reject paths outside that directory, absolute Windows paths and alternate data stream paths, and limit text files to 1 MB. Writes replace existing contents. These checks are local prototype guardrails, not an OS security sandbox. Only use this as a trusted local application; do not expose it publicly.

The executor creates and reads files; it does not execute generated programs, run shell commands or deploy infrastructure. Manual loops, test execution, self-correction, LangGraph, RAG and MCP remain later phases in the conversation. Results persist in the current Streamlit session; download JSON to retain an execution after restarting.
