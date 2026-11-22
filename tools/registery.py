from tools.calculator import calculator



TOOL_RESGISTERY ={
    "calculator":calculator
}

def execute_tool(tool_name,arguments):
    if not tool_name in TOOL_RESGISTERY:
        raise ValueError(f"Invalid tool requested : {tool_name}")
    tool_function =TOOL_RESGISTERY[tool_name]
    return tool_function(**arguments)
