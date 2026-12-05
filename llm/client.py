import time

from openai import (OpenAI, AuthenticationError,APIConnectionError,APITimeoutError,RateLimitError,APIStatusError)
from config import API_KEY,BASE_URL,MODEL_NAME
from utilities.utility import log
from tools.registry import execute_tool
import json
from tools.schemas import TOOLS
from dotenv import load_dotenv




load_dotenv()
client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    timeout=120.0,
    max_retries=2
)



MAX_ITERATION=10


def get_response(message):
    for _ in range(MAX_ITERATION):
        log(f"LLM iteration:{ _ + 1}")
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=message,
                tools=TOOLS,
                tool_choice="auto"
            )

            response = response.choices[0].message
            

            if(response.tool_calls):
                message.append(response.model_dump(exclude_none=True))
                for tool_call in response.tool_calls:
                    function_name=tool_call.function.name
                    tool_call_id=tool_call.id
                    arguments = None
                    status = "SUCCESS"
                    execution_time = 0.0
                    try:
                        arguments=json.loads(tool_call.function.arguments)

                        if not isinstance(arguments, dict):
                            raise ValueError("Tool arguments must be a JSON object")
                        start_time = time.time()
                        try:
                            result = execute_tool(function_name, arguments)
                        finally:
                            execution_time = time.time() - start_time
                            # print(f"Execution time: {execution_time:.2f} seconds")

                        
                        # result = execute_tool(function_name, arguments)
                        
                    except (json.JSONDecodeError,ValueError) as e :
                        status = "FAILED"
                        result = f"Invalid JSON arguments: {str(e)}"

                    except Exception as e:
                        status = "FAILED"
                        result = f"Tool execution failed: {str(e)}"
            
                    log("\n========== TOOL EXECUTION ==========")
                    log(f"Tool       : {function_name}")
                    log(f"Call ID    : {tool_call_id}")
                    log(f"Status     : {status}")
                    log(f"Duration   : {execution_time:.2f} seconds")
                    log(f"Result     : {result}")
                    log("====================================")
                    
                    message.append({
                                "role": "tool",
                                "tool_call_id": tool_call_id,
                                "content": str(result)
                            })

                continue
            if response.content:
                    return response.content

            # Case 3: Neither text nor tool calls
            raise ValueError(
                "The model returned neither text nor tool calls"
            )
        except AuthenticationError as e:
            print("Authentication failed:", str(e))
            return None

        except APIConnectionError as e:
            print("API connection error:", str(e))
            return None

        except APITimeoutError as e:
            print("API request timed out:", str(e))
            return None

        except RateLimitError as e:
            print("Rate limit exceeded:", str(e))
            return None

        except APIStatusError as e:
            print("API status:", e.status_code)
            print("API details:", e.response.text)
            return None
        except ValueError as e :
            print(f"Invalid rewsponse :{e}")
            return None
    return "Maximum tool-calling iterations reached."

