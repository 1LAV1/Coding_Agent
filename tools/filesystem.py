from pathlib import Path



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


def request_approval(path, content):
    print("Proposed file:", path)
    print("Proposed content:")
    print(content)
    answer = input("Do you approve? (yes/no): ").strip().lower()
    if answer !='yes':
        return False
    return True

    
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
        return "File creation rejected by user"
    try:
     file_path.write_text(content, encoding="utf-8")
    except OSError as e :
        raise ValueError(f"File writing failed: {e}")
    
    return "file written successfully"
    
    

   
  
   
       












   



