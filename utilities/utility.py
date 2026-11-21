from dotenv import load_dotenv
import os


START_SEQUENCE = "\033[92m"
END_SEQUENCE = "\033[0m"

load_dotenv()
def log(text):
    if os.getenv("DEBUG", "").lower() == "true":
        print(f"  {START_SEQUENCE}{text}{END_SEQUENCE}")