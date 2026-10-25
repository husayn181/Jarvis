# TODO: Make CLI using Typer (DONE)
# TODO: Use Ollama model (DONE)
# TODO: Make it a constant conversation where it doesn't close after each prompt (DONE)
# TODO: Remembers conversation history within a session (DONE)
# TODO: Make PyTest
# TODO: Saves conversation history to SQLite so you can look back at past sessions
# TODO: Basic commands: jarvis chat, jarvis history, jarvis clear
import typer
from ollama import chat

app = typer.Typer()

def speak(history: list) -> dict:
    """
    Connects to Ollama model, sends the conversation history, prints model response
    and returns the model response as a dictionary.
    """

    response = chat(
        model = "llama3.2",
        messages = history,       
    )

    response_role = response.message.role
    response_content = response.message.content
    response_dict = {
        "role": response_role,
        "content": response_content
    }
    return response_dict


@app.command("chat")
def conversation() -> None:
    conversation_history = []
    print("Type something (type 'quit' to exit)")
    while True:
        user_response = input()
        if user_response.lower() == "quit":
            break
        model_input = {
                    "role": "user",
                    "content": user_response
               }
        conversation_history.append(model_input)           
        model_response = speak(conversation_history)
        print(model_response["content"])
        conversation_history.append(model_response)


@app.callback()
def callback():
    """Just has a single command 'chat'. Will add
    clear and history commands in next version."""
    pass


def main():
    app()


if __name__ == "__main__":
    main()
