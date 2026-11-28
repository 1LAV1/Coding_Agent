import unittest
from unittest.mock import MagicMock, patch
from llm.client import MAX_ITERATION, get_response
from tools.terminal import run_command, run_tests


class TestTerminal(unittest.TestCase):
        def test_run(self):
            result =run_command(["python", "--version"])
            self.assertEqual(result["returncode"], 0)
            self.assertIn("Python", result["stdout"])   

        def test_blocked_command(self):
            with self.assertRaises(ValueError):
                run_command(["rm", "-rf", "."])
        def test_empty_command(self):
            with self.assertRaises(ValueError):
                run_command([])


        def test_invalid_command_format(self):
            with self.assertRaises(ValueError):
                run_command("python --version")


        def test_run_tests(self):
            result = run_tests("tests/test_file_system.py")
            print("stdout", result["stdout"],
                            "stderr", result["stderr"],
                            "returncode", result["returncode"]) 
                
            
            self.assertEqual(result["returncode"], 0)
            self.assertIn("passed", result["stdout"])


        def test_max_iterations(self):
            fake_response = MagicMock()
            fake_response.choices[0].message.tool_calls = [
                MagicMock(
                    id="test_call_1",
                    function=MagicMock(
                        name="calculator",
                        arguments='{"a": 1, "b": 2, "operation": "add"}'
                    )
                )
            ]
            fake_response.choices[0].message.model_dump.return_value = {
                "role": "assistant",
                "tool_calls": []
            }

            with patch("llm.client.client.chat.completions.create",
                    return_value=fake_response) as mock_llm:

                result = get_response([])

            assert result == "Maximum tool-calling iterations reached."
            assert mock_llm.call_count == MAX_ITERATION