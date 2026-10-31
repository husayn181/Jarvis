from main import speak
import copy
import main
from types import SimpleNamespace


def test_speak_return_and_chat_args(monkeypatch):
    history = [{
        "role": "user",
        "content": "Hello World",
    }]

    kwargs_dict = {}

    def fake(**kwargs):

        kwargs_dict.update(kwargs)
        return SimpleNamespace(message=SimpleNamespace(role="assistant", content="Hello!"))

    history_copy = copy.deepcopy(history)
    monkeypatch.setattr(main, "chat", fake)
    result = speak(history)
    assert result["role"] == "assistant"
    assert result["content"] == "Hello!"
    assert kwargs_dict["model"] == "llama3.2"
    assert kwargs_dict["messages"] == history_copy