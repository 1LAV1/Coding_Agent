
calculator_schema = {
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "Performs mathematical calculations.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {
                    "type": "number",
                    "description": "First number"
                },
                "b": {
                    "type": "number",
                    "description": "Second number"
                },
                "operation": {
                    "type": "string",
                    "enum": [
                        "add",
                        "subtract",
                        "multiply",
                        "divide"
                    ],
                    "description": "Mathematical operation"
                }
            },
            "required": ["a", "b", "operation"],
            "additionalProperties": False
        }
    }
}


run_command_schema = {
    "type": "function",
    "function": {
        "name": "run_command",
        "description": "used for running commands in terminal",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {
                        "type": "array",
                        "items": {
                            "type": "string"
                        },
                        "description": "Command and its arguments as a list of strings"
                    },
               
            },
            "required": ["command"],
            "additionalProperties": False,
        }
    }
}

run_tests_schema= {
    "type": "function",
    "function": {
        "name": "run_tests",
        "description": "Runs the project's test suite using pytest.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False,


        }
    }
}


get_project_tree_schema={
    "type":"function",
    "function":{
        "name":"get_project_tree",
        "description":"Get the project directory structure by recursively listing folders and files. Use this tool when you need to understand the project layout or identify relevant files. Returns the project tree as text.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False,
        
        
        }
    }
}



get_project_summary_schema = {
    "type": "function",
    "function": {
        "name": "get_project_summary",
        "description": "Generate a summary of the project, including its directory structure, dependencies, and important project files.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        }
    }
}


get_changed_files_schema={
    "type": "function",
        "function": {
            "name": "get_changed_files",
            "description": "Get the Git working tree status and identify modified, added, untracked, and deleted files in the project.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
}



search_text_schema={
    "type":"function",
    "function":{
        "name":"search_text",
        "description": "Search for a specific keyword or phrase inside Python files throughout the project workspace. Returns matching file paths, line numbers, and matching lines. Use this tool when you need to find where a function, variable, class, or specific text appears in the codebase.",
        "parameters":{
            "type":"object",
            "properties":{
                "keyword":{
                    "type":"string",
                    "description":"the keyword that needed to be seached"
                }
            },
            "required": ["keyword"],
            "additionalProperties": False
        }
    }
}

find_symbols_schema = {
    "type": "function",
    "function": {
        "name": "find_symbols",
        "description": "Find Python function and class definitions throughout the current project. Returns symbol names, types, file paths, and line numbers.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        }
    }
}


read_source_file_schema = {
    "type": "function",
    "function": {
        "name": "read_source_file",
        "description": "Read a source file from the project workspace. Supports reading the entire file or a specific line range. Maximum output is 300 lines.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path of the source file relative to the project workspace."
                },
                "start_line": {
                    "type": ["integer", "null"],
                    "description": "Starting line number, optional."
                },
                "end_line": {
                    "type": ["integer", "null"],
                    "description": "Ending line number, optional."
                }
            },
            "required": ["path"],
            "additionalProperties": False
        }
    }
}









TOOLS = [
    calculator_schema,
    run_command_schema,
    run_tests_schema,
    get_project_tree_schema,
    search_text_schema,
    find_symbols_schema,
    read_source_file_schema,
    get_project_summary_schema,
    get_changed_files_schema
    
]