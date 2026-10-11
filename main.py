# TODO: Make CLI using Typer (DONE)
# TODO: Use Ollama model (DONE)
# TODO: Make it a constant conversation where it doesn't close after each prompt (DONE)
# TODO: Remembers conversation history within a session
# TODO: Saves conversation history to SQLite so you can look back at past sessions
# TODO: Basic commands: jarvis chat, jarvis history, jarvis clear
import typer
from ollama import chat

app = typer.Typer()

def speak(user_input: str) -> None:
    """
    Connects to Ollama model and sends the user input.
    """
    response = chat(
        model = "llama3.2",
        messages = [
            {
                "role": "user",
                "content": user_input
            }
        ],
        
    )

    print(response.message.content)

@app.command("chat")
def conversation() -> None:
    while True:
        user_response = input("Type something (type 'quit' to exit)\n")
        if user_response.lower() == "quit":
            break
        speak(user_response)

def main():
    app()


if __name__ == "__main__":
    main()
