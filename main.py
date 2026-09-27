# TODO: Make CLI using Typer
# TODO: Connects to Claude API
# TODO: Remembers conversation history within a session
# TODO: Saves conversation history to SQLite so you can look back at past sessions
# TODO: Basic commands: jarvis chat, jarvis history, jarvis clear
import typer

app = typer.Typer()

@app.command()
def startup():
    print("Hello, I am Jarvis. How can I help you today?")


@app.command()
def help() -> None:
    print("""\nCommands available:\n
    - 'jarvis chat': starts chatting\n
    - 'jarvis history': shows conversation history\n
    - 'jarvis clear': clears conversation history\n""")

def main():
    app()


if __name__ == "__main__":
    main()
