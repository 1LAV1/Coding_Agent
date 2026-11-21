from openai import (OpenAI, AuthenticationError,APIConnectionError,APITimeoutError,RateLimitError,APIStatusError)
from config import API_KEY,BASE_URL,MODEL_NAME
from utilities import log
import os
from dotenv import load_dotenv




load_dotenv()
client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    timeout=30.0,
    max_retries=2
)

def get_response(message):
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=message
        )
        content=response.choices[0].message.content
        if not content or not content.strip():
            raise ValueError("The Model returned an empty response")
        return content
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