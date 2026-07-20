import pytest

from python_app.__main__ import greeting, main


def test_greeting_normalizes_outer_whitespace() -> None:
    assert greeting("  Pixi  ") == "Hello, Pixi!"


def test_greeting_rejects_an_empty_name() -> None:
    with pytest.raises(ValueError, match="name must not be empty"):
        greeting("   ")


def test_main_prints_the_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["Codex"]) == 0
    assert capsys.readouterr().out == "Hello, Codex!\n"
