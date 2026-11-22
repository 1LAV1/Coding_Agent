from openai import (OpenAI, AuthenticationError,APIConnectionError,APITimeoutError,RateLimitError,APIStatusError)
from config import API_KEY,BASE_URL,MODEL_NAME
from utilities.utility import log
from tools.registery import TOOL_RESGISTERY
import json
from tools.schemas import calculator_schema
from dotenv import load_dotenv




load_dotenv()
client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    timeout=30.0,
    max_retries=2
)






def get_response(message):
    while True:

        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=message,
                tools=[calculator_schema],
                tool_choice="auto"
            )

            response = response.choices[0].message
            message.append(response.model_dump(exclude_none=True))

            if(response.tool_calls):

                for tool_call in response.tool_calls:
                    function_name=tool_call.function.name
                    arguments=json.loads(tool_call.function.arguments)
                    tool_call_id=tool_call.id
                    print("Function:", function_name)
                    print("Arguments:", arguments)
                    print("Tool Call ID:", tool_call_id)
                    function_to_call = TOOL_RESGISTERY.get(function_name)

                    if function_to_call:
                        try:
                            result = function_to_call(**arguments)
                        except Exception as e:
                            result = f"Tool execution failed: {str(e)}"
                    else:
                        result = f"Unknown function: {function_name}"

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
        except AuthenticationError :
            log("authentication failed , check your api key  ")
        except APIConnectionError:
            log("Unable to connect to llm server")
        except APITimeoutError:
            log("The request timed out")
        except RateLimitError:
            log("Rate limit exceded. Try again later")
        except APIStatusError as e:
            print(f"API returned an error : {e.status_code}")
        except ValueError as e :
            print(f"Invalid rewsponse :{e}")
            return None