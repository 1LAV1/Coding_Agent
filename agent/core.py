import json


from llm.client import get_response
from agent.context import ProjectContext



class Agent:
    def __init__(self):
        self.project_context=ProjectContext()
        self.messages=[]
        self.messages.extend(self.build_system_message())



    def get_context(self):
        return self.project_context.context

    def refresh_context(self):
        
        self.project_context.refresh()
        data=self.build_system_message()
        self.messages[0]['content']=data[0]['content']

    def build_system_message(self):
        data=self.get_context()
        context=json.dumps(data,indent=2)

        return [{
            "role":"system",
            "content":context
        }]

    def build_messages(self,user_input):
        
        self.messages.append({
            "role":"user",
            "content":user_input
        })
        return self.messages

    def run(self,user_input):
        messages=self.build_messages(user_input)
        response=get_response(messages)
        if  response is None :
            return None
        assistant_message={
            "role":"assistant",
            "content":response
        }
        self.messages.append(assistant_message)
        print("\nDEBUG: CONVERSATION HISTORY")
        print(self.messages)
        return response