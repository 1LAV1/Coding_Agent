import difflib
from pathlib import Path


from terminal_ui.interface import success, warning,show_diff
from rich.console import Console
from rich.syntax import Syntax

console = Console()


WORKSPACE = Path.cwd().resolve()
EXCLUDED_ITEMS = {
    ".git",
    "ai",
    ".env",
    "__pycache__",
}
MAX_FILE_SIZE=1024*1024
    
def file_valiadtion(path):
    file_path= Path(path).resolve()
    if not file_path.is_relative_to(WORKSPACE):
        raise ValueError("Access denied: outside workspace")
    
    if not file_path.is_file(): 
        raise ValueError("Invalid file path")



def request_approval(path, content):
    # print("Proposed file:", path)
    # print("Proposed content:")
    # print(content)
    answer = input("Do you approve? (yes/no): ").strip().lower()
    if answer !='yes':
        return False
    return True
    # Path(path).write_text("Changed by another process!", encoding="utf-8")
    # return True

def list_files(folder):
    folder=Path(folder).resolve()
    

    if not folder.is_relative_to(WORKSPACE):
        raise ValueError("Access denied: outside workspace")
    
    if not folder.exists() or not folder.is_dir():
        raise ValueError("Invalid directory")
    files=[]
    for item in folder.iterdir():
     if  item.name in EXCLUDED_ITEMS:
        continue
     files.append(str(item.relative_to(WORKSPACE)))
    return files




def read_file(path):
   
    file_path= Path(path).resolve()
    if not file_path.is_relative_to(WORKSPACE):
            raise ValueError("Access denied: outside workspace")

    if not file_path.is_file(): 
        raise ValueError("Invalid file path")
    
    file_size = file_path.stat().st_size
    if file_size > MAX_FILE_SIZE:
        raise ValueError("File exceeds maximum allowed size")
    try:
        content = file_path.read_text(encoding="utf-8")
        return content


    except UnicodeDecodeError:
        raise ValueError("File is not valid UTF-8 text")
    except PermissionError:
        raise ValueError("permission  denied while reading this file")
    except OSError as e:
        raise ValueError(f"Error reading file: {e}")




    
def write_file(path,content):

    file_path= Path(path).resolve()
    if not file_path.is_relative_to(WORKSPACE):
            raise ValueError("Access denied: outside workspace")

    if file_path.exists():
        if file_path.is_dir():
            raise ValueError("Path points to a directory")
        raise ValueError("File already exists")
    
    if not file_path.parent.is_dir():
        raise ValueError("Parent directory does not exist")
    
    
    if not request_approval(path, content):
        message = "File creation rejected by user."
        warning(message)
        return message
    try:
     file_path.write_text(content, encoding="utf-8")
    except OSError as e :
        raise ValueError(f"File writing failed: {e}")
    
    message = "File written successfully."
    success(message)
    return message
    
    
def edit_file(path,old_text,new_text):

    file_path= Path(path).resolve()

    if not file_path.is_relative_to(WORKSPACE):
            raise ValueError("Access denied: outside workspace")

    if not file_path.is_file():
        raise ValueError("Invalid file path")

    if not old_text:
        raise ValueError("old_text cannot be empty")
    
    content =read_file(file_path)

    if old_text not in content:
        raise ValueError("Target text not found in file ")
    
    updated_content=content.replace(old_text,new_text,1)
    
    diff = difflib.unified_diff(
        content.splitlines(),
        updated_content.splitlines(),
        fromfile="Original",
        tofile="Modified",
        lineterm=""
    )

    diff_output = "\n".join(diff)
    
    show_diff(diff_output)
    
    
    if not request_approval(path, diff_output):
     message = "File editing rejected by user."
     warning(message)
     return message
    
    current_content = read_file(file_path)

    if current_content != content:
        message = "File changed since it was reviewed. Please try again."
        warning(message)
        raise ValueError(message)
        
    
    try :
     file_path.write_text(updated_content, encoding="utf-8")
    except OSError as e:
        raise ValueError(f"error occured while writing the file : {e}")
    
    message = "File edited successfully."
    success(message)
    return message
  
   
       
def delete_file(path):
    # 1. Resolve path
    file_path= Path(path).resolve()
    # 2. Validate workspace
    if not file_path.is_relative_to(WORKSPACE):
        raise ValueError("Access denied: outside workspace")
    # 3. Validate that it is an existing file
    if not file_path.is_file():
        raise ValueError("Invalid file path")
    # 4. Display the proposed deletion
    message = f"Delete file: {file_path.name}?"
    # 5. Request approval
    original_stat = file_path.stat()
    if not request_approval(path, message):
         message = "File deletion rejected by user."
         warning(message)
         return message
    # 6. Delete using unlink()
    current_stat = file_path.stat()

    if (current_stat.st_dev, current_stat.st_ino) != (
        original_stat.st_dev,
        original_stat.st_ino
    ):
        raise ValueError("File was replaced during approval. Deletion cancelled.")
    try:
        file_path.unlink()
    except OSError as e:
        raise ValueError(f"File deletion failed: {e}")

    # 7. Return success message
    message = "File deleted successfully."
    success(message)
    return message