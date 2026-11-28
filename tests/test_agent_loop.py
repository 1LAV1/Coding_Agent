import unittest
from unittest.mock import patch, MagicMock
from llm.client import get_response



class TestAgentLoop(unittest.TestCase):
    @patch("llm.client.client.chat.completions.create")
    def test_malformed_json_arguments(self, mock_create):   
    
        mock_tool_call = MagicMock()
        mock_tool_call.id = "call_test_123"
        mock_tool_call.function.name = "calculator"
        mock_tool_call.function.arguments = '{"a": 1, "b": '

        mock_message = MagicMock()
        mock_message.tool_calls = [mock_tool_call]
        mock_message.content = None
        mock_message.model_dump.return_value = {
            "role": "assistant",
            "tool_calls": []
        }

        mock_response = MagicMock()
        mock_response.choices[0].message = mock_message

        final_message = MagicMock()
        final_message.tool_calls = None
        final_message.content = "Invalid arguments were handled."

        final_message.model_dump.return_value = {
            "role": "assistant",
            "content": "Invalid arguments were handled."
        }

        final_response = MagicMock()
        final_response.choices[0].message = final_message

        mock_create.side_effect = [mock_response, final_response]

        conversation = []

        result = get_response(conversation)

        self.assertEqual(result, "Invalid arguments were handled.")

        tool_messages = [
            msg for msg in conversation
            if msg.get("role") == "tool"
        ]

        self.assertEqual(len(tool_messages), 1)

        self.assertEqual(
            tool_messages[0]["tool_call_id"],
            "call_test_123"
        )

        self.assertIn(
            "Invalid JSON arguments",
            tool_messages[0]["content"]
)