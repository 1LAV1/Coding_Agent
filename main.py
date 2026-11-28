
from utilities.utility import log
from llm.client import get_response
from terminal_ui.interface import warning


def main():
    log("==============================================================")
    log("                 Welcome to the Terminal Coding agent!        ")
    log("==============================================================")

    conversation=[]
    while True:
        user_input= input("\nEnter your command (or type 'exit' to quit): ")

        if(user_input.lower() in ['exit', 'quit', 'q', 'close']):
            log("Exiting the Terminal Coding agent. Goodbye!")
            break

        if  not user_input.strip() :
            print("Please enter a valid command.")
            continue

        conversation.append({
            "role": "user",
            "content": user_input
        })
        print("Processing your command...")
        try:
            response = get_response(conversation)

            if response is None:
                print("Agent : I could not generate a response . PLease try again .")
                conversation.pop()
                continue

            conversation.append({
                "role":"assistant",
                "content":response,
            })

            print(f"\nResponse:\n{response}")

        except Exception as e:
            log(f"Error occurred while processing the command: {e}")
            print("An error occurred while processing your command. Please try again.")


if __name__ == "__main__":
    try :
        main()
    except KeyboardInterrupt :
        warning("\n Agent Stopped by user ")
    