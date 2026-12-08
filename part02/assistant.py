from openai import OpenAI  # Bring in the tool that lets this program talk to an AI.
from dotenv import load_dotenv  # Bring in the tool that reads settings from a .env file.
import os  # Bring in tools for reading settings from the computer.

# Read the saved settings so the program can use them.
load_dotenv()  # Load settings such as the server address, key, and model name.

# Set up a connection to the AI service.
client = OpenAI(  # Make a client that will send messages to the AI.
    base_url=os.getenv("BASE_URL"),  # Get the AI service address from the settings.
    api_key=os.getenv("API_KEY")  # Get the access key from the settings.
)  # Finish setting up the client.

print("=" * 40)  # Print a line made of 40 equal signs.
print("      Shivam's AI Assistant")  # Show the name of this program.
print("=" * 40)  # Print another line to frame the name.
messages = []  # Stores the whole conversation so the AI remembers context.

while True:  # Keep chatting until the user chooses to stop.

    user_input = input("\nYou : ")  # Ask the user to type a message.
    messages.append(
        {"role": "user",
         "content": user_input
        }
    )  # Add the user's message to the list.

    if user_input.lower() == "quit":  # Check if the user typed "quit" in any letter case.
        print("\nAI  : Goodbye! Have a great day.")  # Say goodbye before stopping.
        break  # Leave the loop and end the chat.

    response = client.chat.completions.create(  # Send the user's message to the AI.
        model=os.getenv("MODEL"),  # Choose the AI model named in the settings.
        messages=messages  # Use the list of messages for the AI.
    )  # Finish sending the request and save the AI's reply.

    ai_reply = response.choices[0].message.content  # Get the AI's reply from the response.
    print("\nAI  : " + ai_reply)  # Show the AI's reply

    # Save the AI's reply
    messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    ) # Add the AI's reply to the list of messages for context in future replies
    # temporary print to show the conversation history so far
    print("\n=============Conversation History so far ===============")  # Show the conversation history.

    for message in messages:
        print(f"{message['role'].capitalize()} : {message['content']}")  # Print the role and content of each message in the conversation.

    print("\n=========================================================")  # Print a line to separate the conversation history from the next user input.




