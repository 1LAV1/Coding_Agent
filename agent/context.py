from tools.code_base import get_project_tree
from tools.git_tools import get_changed_files

class ProjectContext():
    
    def __init__(self):
        self.context={
            "project_tree":get_project_tree(),
            "changed_files":get_changed_files(),
            "recent_files":{}
        }

    @staticmethod
    def get_file_paths(files):
        files=files.splitlines()

        paths=[]
        for file in files:
            if not file:
                continue
            git_status=file[:2]
            path=file[3:]
            paths.append(path)

        return paths



    
    def refresh(self):
        current_tree=get_project_tree()
        changed_files=get_changed_files()
        changed_paths=self.get_file_paths(changed_files)
        self.context["project_tree"]=current_tree
        self.context["changed_files"]=changed_files

        for recent_file in list(self.context['recent_files'].keys()):

            if recent_file in changed_paths:
                self.remove_file(recent_file)

    def add_file(self,file_path,content):
        
        self.context['recent_files'][file_path]=content

    def remove_file(self,file_path):
        
        self.context['recent_files'].pop(file_path,None)

