from tools.calculator import calculator
from tools.terminal import run_command,run_tests
from tools.code_base import get_project_tree,get_project_summary
from tools.git_tools import get_changed_files
from tools.search import find_symbols, search_text,read_source_file



TOOL_RESGISTERY ={
    "calculator":calculator,
    "run_command":run_command,
    "run_tests":run_tests,
    "get_project_tree":get_project_tree,
    "get_project_summary":get_project_summary,
    "search_text":search_text,
    "find_symbols": find_symbols,
    "read_source_file": read_source_file,
    "get_changed_files": get_changed_files,
    
}

def execute_tool(tool_name,arguments):
    if not tool_name in TOOL_RESGISTERY:
        raise ValueError(f"Invalid tool requested : {tool_name}")
    tool_function =TOOL_RESGISTERY[tool_name]
    return tool_function(**arguments)
