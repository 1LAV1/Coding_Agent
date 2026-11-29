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


