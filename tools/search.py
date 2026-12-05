from pathlib import Path
import ast
import os 



EXCLUDED_DIRS = {
    ".git",
    "ai",
    "__pycache__",
    ".pytest_cache",
    ".venv"
}
MAX_CONTEXT_LINES = 300


WORKSPACE = Path.cwd().resolve()

def find_files(directory: str):
    directory=Path(directory).resolve()
    if not directory.is_relative_to(WORKSPACE):
        raise ValueError("Trying to access directories outside the workspace ")
    if not directory.is_dir():
        raise ValueError("Not a directory")
    result = []

    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]

        for file in files:
            if file.endswith(".py"):
                result.append(Path(root) / file)

    return result
    



def search_text(keyword):
    
    result=find_files(WORKSPACE)
    matches=[]

    for file_path in result:
        try:
            with open(file_path,'r',encoding='utf-8') as file:
                content = file.readlines()

            for line_number, line in enumerate(content, start=1):
                if keyword not in line :
                    continue
                matches.append({
                    "file_path":str(file_path),
                    "line_number":line_number,
                    "line":line.strip()
                })
        except UnicodeDecodeError as e:
            continue
        except OSError:
            continue
    return matches


def find_symbols(directory=None):
    if directory==None:
        directory=WORKSPACE
    result=find_files(directory=directory)
    symbols=[]
    for file_path in result:
        try:
            with open(file_path,'r',encoding='utf-8') as file:
                content=file.read()

            tree = ast.parse(content)

            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    symbols.append({
                        "name": node.name,
                        "type": "function",
                        "file_path": str(file_path),
                        "line_number": node.lineno
                    })
                    

                elif isinstance(node, ast.ClassDef):
                    symbols.append({
                        "name": node.name,
                        "type": "class",
                        "file_path": str(file_path),
                        "line_number": node.lineno
                    })
        except UnicodeDecodeError:
            continue
        except OSError:
            continue
        except SyntaxError:
            continue
                
    return symbols


def read_source_file(path, start_line=None, end_line=None):
    file_path=Path(path).resolve()

    if not file_path.is_relative_to(WORKSPACE):
                raise ValueError("Access denied: outside workspace")

    if not file_path.is_file():
                raise ValueError("Invalid file_path path")
    
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.readlines()

    # 4. Validate line range
        
        # Case 1: Read entire file
        if start_line is None and end_line is None:

            if len(content) > MAX_CONTEXT_LINES:
                raise ValueError(
                    "Requested content exceeds maximum context limit"
                )

        # Case 2: Only one line argument provided
        elif start_line is None or end_line is None:
            raise ValueError("Both start_line and end_line are required")

        # Case 3: Both line arguments provided
        else:

            if (
                isinstance(start_line, bool)
                or isinstance(end_line, bool)
                or not isinstance(start_line, int)
                or not isinstance(end_line, int)
            ):
                raise ValueError("Line numbers must be integers")

            if start_line < 1 or end_line < start_line:
                raise ValueError("Invalid line range")

            if end_line > len(content):
                raise ValueError("End line exceeds file length")

            if end_line - start_line + 1 > MAX_CONTEXT_LINES:
                raise ValueError(
                    "Requested content exceeds maximum context limit"
                )

            content = content[start_line - 1:end_line]


        

        # 5. Return selected content
        return "".join(content)   

    except UnicodeDecodeError:
        raise ValueError("File is not valid UTF-8 text")
    except PermissionError:
        raise ValueError("Permission denied while reading this file")
    except OSError as e:
        raise ValueError(f"Error reading file: {e}")