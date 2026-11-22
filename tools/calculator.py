# from tools.registery import TOOL_RESGISTERY
from utilities.utility import log
import json



# def run_tool(tool_call):
#     func_name=tool_call.function.name
#     func_args={}
#     try:
#         func_args=json.loads(tool_call.function.arguments)
#         log(f"  tool call: {func_name} with args {func_args}")
#         fn = TOOL_RESGISTERY[func_name]
#         result=fn(**func_args )
#     except Exception as e:
#         result=f"Error calling function {func_name}: {str(e)}"
#     log(f"{result}")

#     return str(result)



def calculator(a,b,operation):
    if operation=='add' :
        return a+b

    elif operation=='substract':
        return a-b

    elif operation=='multiply':
        return a*b

    elif operation =='divide':
        if b==0:
            raise ValueError(f"dive by zero not allowed")
        return a/b    
            
    elif operation =='power':
        if(b==0):
            return 1 
        else:
            return pow(a,b)

    elif operation=='modulus':
        if b==0:
            raise ValueError(f"dive by zero not allowed")
        
        return a%b;

    elif operation=='floor_divide':
        if b==0:
            raise ValueError(f"dive by zero not allowed")
        return a//b

    elif operation=='percentage':
        return a*0.01*b;
        


    else :
        raise ValueError(f"unsupported operation {operation}")

