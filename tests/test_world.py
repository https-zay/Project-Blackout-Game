"""Project Blackout | MS539 - Programming Concepts

Module: test_world.py
Version: 0.6.0
Purpose: Verify navigation, controlled hazards, mission rules and game endings.
"""

import pytest

import main
import world


# =====================================================================
# Movement and random environmental events
# =====================================================================

def test_world_has_five_connected_locations():
    facility = world.create_world()
    assert len(facility) == 5
    for location, room in facility.items():
        for destination in room["exits"]:
            assert destination in facility
            assert location in facility[destination]["exits"]


def test_valid_movement(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "1")
    assert world.move_player("Control Room", world.create_world(), 100, 75.0) == (
        "Maintenance Room", 100, 70.0
    )


def test_invalid_movement_retries_without_extra_cost(monkeypatch, capsys):
    responses = iter(["9", "abc", "1"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    result = world.move_player("Control Room", world.create_world(), 100, 75.0)
    assert result == ("Maintenance Room", 100, 70.0)
    assert capsys.readouterr().out.count("Invalid destination") == 2


def test_cancel_movement_preserves_state(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "0")
    assert world.move_player("Control Room", world.create_world(), 100, 75.0) == (
        "Control Room", 100, 75.0
    )


@pytest.mark.parametrize("health, expected", [(100, 85), (15, 0), (10, 0)])
def test_electrical_hazard_damage(monkeypatch, health, expected):
    monkeypatch.setattr(world.random, "randint", lambda low, high: 1)
    assert world.generate_event("Emergency Corridor", world.create_world(), health) == expected


def test_safe_hazard_roll(monkeypatch):
    monkeypatch.setattr(world.random, "randint", lambda low, high: 2)
    assert world.generate_event("Emergency Corridor", world.create_world(), 100) == 100


def test_battery_reaches_zero_without_going_negative(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "1")
    assert world.move_player("Control Room", world.create_world(), 100, 3.0)[2] == 0.0


# =====================================================================
# Objective and full game flow
# =====================================================================

def test_generator_requires_fuse():
    assert world.interact_with_systems("Generator Room", [], False, 75.0) == (False, False, 75.0)


@pytest.mark.parametrize("inventory, powered, won", [
    ([], True, False),
    (["Access Keycard"], False, False),
    (["Access Keycard"], True, True),
])
def test_exit_requires_keycard_and_power(inventory, powered, won):
    assert world.interact_with_systems("Emergency Exit", inventory, powered, 75.0)[1] is won


def test_successful_escape(monkeypatch, capsys):
    responses = iter(["Isiah", "1", "1", "2", "1", "2", "2", "1", "3", "5", "1", "1", "1", "4", "5"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    monkeypatch.setattr(world.random, "randint", lambda low, high: 2)
    main.main()
    output = capsys.readouterr().out
    assert "MISSION COMPLETE" in output
    assert "Final health: 100/100" in output
    assert "Final battery: 25.0%" in output


def test_health_depletion_ends_game(capsys):
    main.display_ending("Isiah", 0, 30.0, False)
    assert "Your injuries were too severe" in capsys.readouterr().out


def test_battery_depletion_ends_game(monkeypatch, capsys):
    responses = iter(["Isiah"] + ["1", "1"] * 15)
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    main.main()
    assert "Your flashlight battery is depleted" in capsys.readouterr().out


def test_health_depletion_terminates_play(monkeypatch, capsys):
    responses = iter(["Isiah"] + ["1", "2", "1", "1"] * 6 + ["1", "2"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    monkeypatch.setattr(world.random, "randint", lambda low, high: 1)
    main.main()
    assert "Your injuries were too severe" in capsys.readouterr().out
