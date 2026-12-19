"""Project Blackout | MS539 - Programming Concepts

Module: test_regression.py
Version: 1.0.0
Purpose: Guard against a crash when the player closes the terminal input stream.
"""

import main


# =====================================================================
# Regression: input stream closure
# =====================================================================

def test_closed_input_exits_cleanly(monkeypatch, capsys):
    """Closing input during gameplay should exit without raising EOFError."""
    responses = iter(["Isiah"])

    def read_input(prompt):
        response = next(responses, None)
        if response is None:
            raise EOFError("Input stream closed")
        return response

    monkeypatch.setattr("builtins.input", read_input)
    main.main()
    assert "Game ended" in capsys.readouterr().out


def test_interrupt_at_destination_exits_cleanly(monkeypatch, capsys):
    responses = iter(["Isiah", "1"])

    def read_input(prompt):
        response = next(responses, None)
        if response is None:
            raise KeyboardInterrupt
        return response

    monkeypatch.setattr("builtins.input", read_input)
    main.main()
    assert "Game ended" in capsys.readouterr().out
