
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


TOOLS = [
    calculator_schema,
    run_command_schema,
    run_tests_schema
]