import subprocess
from pathlib import Path
import sys 
WORKSPACE =Path.cwd().resolve()



COMMAND_POLICIES = {
    "python": {
        "allowed_args": [
            ["--version"]
        ]
    },
    "git": {
        "allowed_args": [
            ["status"],
            ["commit"],
            ["add"],
            ["diff"],
            ["log"]
        ]
    },
        "touch":{
            "allowed_args":[
                ["filename"],
            ]
        }
    
}



def request_command_approval(command):
    print(f"Command requires approval: {command}")

    answer = input(
        "Do you want to execute this command? (yes/no): "
    )

    return answer.strip().lower() == "yes"



def validate_command(command):
    if not command:
        raise ValueError("Command cannot be empty")

    if not isinstance(command,list):
        raise ValueError("Command is not in valid format")
    
    for x in command:
        if not isinstance(x,str):
            raise ValueError("non string value ")
        if not x.strip() :
            raise ValueError("empty command")


    # Continue here
    executable = command[0]
    arguments = command[1:]
    
    if executable not in COMMAND_POLICIES:
        return "blocked"

    allowed_args = COMMAND_POLICIES[executable]["allowed_args"]

    if arguments  in allowed_args:
        return "allowed"

    return "blocked"
    

def run_command(command):

    status =validate_command(command)

    if status == "blocked":
        raise ValueError("Command is blocked")
    elif status=="blocked":
        raise ValueError(f"command is blocked")

    
    
    try:
        result = subprocess.run(
            # What should go here?
            command,
            capture_output=True,
            text=True,
            cwd=WORKSPACE,
            timeout=30

        )
    except FileNotFoundError:
        raise ValueError("Command not found")

    except subprocess.TimeoutExpired:
        raise ValueError("Command execution timed out")
    
    return {'stdout':result.stdout,'stderr':result.stderr,"returncode": result.returncode}

def run_tests(test_path="tests"):
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest",test_path],
            capture_output=True,
            text=True,
            cwd=WORKSPACE,
            timeout=120
        )
    except FileNotFoundError :
        raise ValueError("command not found")
    except subprocess.TimeoutExpired:
        raise ValueError("Command execution timed out")


    return {'stdout':result.stdout,'stderr':result.stderr,"returncode": result.returncode}

