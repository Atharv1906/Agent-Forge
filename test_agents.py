import unittest
from unittest.mock import MagicMock, patch
from google.genai import types
from agents.executor_agent import execute_task
from agents.planner_agent import generate_plan


class AgentTests(unittest.TestCase):
    def test_executor_history_and_limit(self):
        response = MagicMock()
        response.text = "Created file."
        response.function_calls = None

        history_content = [types.Content(parts=[
            types.Part(function_call=types.FunctionCall(name="write_file", args={"filename": "hello.py", "content": "hello"})),
            types.Part(function_response=types.FunctionResponse(name="write_file", response={"result": "created"})),
        ])]

        chat = MagicMock()
        chat.send_message.return_value = response
        chat.get_history.return_value = history_content

        client = MagicMock()
        client.chats.create.return_value = chat

        with patch("agents.executor_agent.create_client", return_value=(client, "test-model")):
            result = execute_task("Create hello.py")
            self.assertEqual([e["type"] for e in result["history"]], ["tool_call", "tool_result"])
            self.assertEqual(result["status"], "finished")
            response.function_calls = [types.FunctionCall(name="list_files", args={})]
            self.assertEqual(execute_task("List files")["status"], "incomplete")

        config = client.chats.create.call_args.kwargs["config"]
        self.assertEqual(config.automatic_function_calling.maximum_remote_calls, 10)

    def test_empty_input_does_not_call_api(self):
        for function in (execute_task, generate_plan):
            with self.assertRaises(ValueError):
                function("  ")

    def test_planner_validates_response(self):
        client = MagicMock()
        client.models.generate_content.return_value.text = '{"objective":"Example","dependencies":[],"files":[],"steps":[],"estimated_minutes":1}'
        with patch("agents.planner_agent.create_client", return_value=(client, "test-model")):
            self.assertEqual(generate_plan("Plan example").objective, "Example")
            client.models.generate_content.return_value.text = "invalid JSON"
            with self.assertRaises(ValueError):
                generate_plan("Plan example")
