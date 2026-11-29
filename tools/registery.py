from tools.calculator import calculator
from tools.terminal import run_command,run_tests
from tools.code_base import get_project_tree



TOOL_RESGISTERY ={
    "calculator":calculator,
    "run_command":run_command,
    "run_tests":run_tests,
    "get_project_tree":get_project_tree
}

def execute_tool(tool_name,arguments):
    if not tool_name in TOOL_RESGISTERY:
        raise ValueError(f"Invalid tool requested : {tool_name}")
    tool_function =TOOL_RESGISTERY[tool_name]
    return tool_function(**arguments)
