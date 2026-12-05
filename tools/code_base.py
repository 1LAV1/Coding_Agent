from pathlib import Path
WORKSPACE=Path.cwd().resolve()


EXCLUDED_DIRS = {
    ".git",
    "ai",
    "__pycache__",
    ".pytest_cache",
    ".venv"
}

EXCLUDED_FILES = {
    ".env",
}


def build_tree(path,level,tree):
    for item in sorted(path.iterdir()):
        

        if item.is_dir():
            if item.name in EXCLUDED_DIRS:
                continue
            tree.append(f"   "*level+f"{item.name}/")
            build_tree(item , level+1,tree)

        elif item.is_file():
            if item.name in EXCLUDED_FILES:
                continue
            tree.append(f"   "*level+f"{item.name}")
        
        
    






def get_project_tree():

    
    tree=[]

    for item in sorted(WORKSPACE.iterdir()):
        if item.is_dir():
            
            if item.name in EXCLUDED_DIRS:
                continue
            
            tree.append(f"{item.name}/")
            build_tree(item,1,tree)

            

        elif item.is_file():
            if item.name in EXCLUDED_FILES:
                continue
            tree.append(item.name)

        # print("\n".join(tree))
    return "\n".join(tree)





def get_project_summary():
    summary = []

    # 1. Project structure
    summary.append("PROJECT STRUCTURE:")
    summary.append(get_project_tree())

    # 2. Dependencies
    requirements_file = WORKSPACE / "requirements.txt"

    summary.append("\nDEPENDENCIES:")
    if requirements_file.is_file():
        dependencies = requirements_file.read_text(encoding="utf-8")
        summary.append(dependencies)
    else:
        summary.append("No requirements.txt found.")

    # 3. Important project files
    important_files = [
        "README.md",
        "pyproject.toml",
        "setup.py",
        "setup.cfg",
        "main.py",
    ]

    summary.append("\nIMPORTANT PROJECT FILES:")
    for filename in important_files:
        if (WORKSPACE / filename).is_file():
            summary.append(filename)

    return "\n".join(summary)
