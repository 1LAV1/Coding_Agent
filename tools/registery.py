from tools.calculator import calculator
from tools.terminal import run_command,run_tests



TOOL_RESGISTERY ={
    "calculator":calculator,
    "run_command":run_command,
    "run_tests":run_tests
}

def execute_tool(tool_name,arguments):
    if not tool_name in TOOL_RESGISTERY:
        raise ValueError(f"Invalid tool requested : {tool_name}")
    tool_function =TOOL_RESGISTERY[tool_name]
    return tool_function(**arguments)
