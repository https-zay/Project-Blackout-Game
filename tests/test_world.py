"""Project Blackout | MS539 - Programming Concepts

Module: test_world.py
Version: 0.7.0
Purpose: Verify navigation, hazards, mission requirements and game endings.
"""

import pytest

import hazard
import main
import world
from item import create_keycard
from player import Player


# =====================================================================
# Navigation and environmental hazards
# =====================================================================

def test_world_has_five_connected_locations():
    facility = world.create_world()
    assert len(facility) == 5
    for name, room in facility.items():
        for destination in room.exits:
            assert destination in facility
            assert name in facility[destination].exits


def test_valid_movement(monkeypatch):
    player = Player("Isiah")
    facility = world.create_world()
    monkeypatch.setattr("builtins.input", lambda prompt: "1")
    world.move_player(player, facility)
    assert player.current_location == "Maintenance Room"
    assert player.health == 100
    assert player.battery_level == 70.0
    assert facility["Maintenance Room"].visited


def test_invalid_movement_retries_without_extra_cost(monkeypatch, capsys):
    player = Player("Isiah")
    responses = iter(["9", "abc", "1"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    world.move_player(player, world.create_world())
    assert player.current_location == "Maintenance Room"
    assert player.battery_level == 70.0
    assert capsys.readouterr().out.count("Invalid destination") == 2


def test_cancel_movement_preserves_state(monkeypatch):
    player = Player("Isiah")
    monkeypatch.setattr("builtins.input", lambda prompt: "0")
    world.move_player(player, world.create_world())
    assert player.current_location == "Control Room"
    assert player.health == 100
    assert player.battery_level == 75.0


@pytest.mark.parametrize("health, expected", [(100, 85), (15, 0), (10, 0)])
def test_electrical_hazard_damage(monkeypatch, health, expected):
    player = Player("Isiah")
    player.health = health
    monkeypatch.setattr(hazard.random, "randint", lambda low, high: 1)
    assert world.create_world()["Emergency Corridor"].hazard.apply_effect(player)
    assert player.health == expected


def test_steam_hazard_damage(monkeypatch):
    player = Player("Isiah")
    monkeypatch.setattr(hazard.random, "randint", lambda low, high: 1)
    world.create_world()["Generator Room"].enter(player)
    assert player.health == 90
    assert player.battery_level == 70.0


def test_safe_hazard_roll(monkeypatch):
    player = Player("Isiah")
    monkeypatch.setattr(hazard.random, "randint", lambda low, high: 2)
    assert not world.create_world()["Emergency Corridor"].hazard.apply_effect(player)
    assert player.health == 100


def test_battery_reaches_zero_without_going_negative(monkeypatch):
    player = Player("Isiah")
    player.battery_level = 3.0
    monkeypatch.setattr("builtins.input", lambda prompt: "1")
    world.move_player(player, world.create_world())
    assert player.battery_level == 0.0
    assert not player.can_continue()


# =====================================================================
# Objectives and game flow
# =====================================================================

def test_generator_requires_fuse():
    player = Player("Isiah")
    player.current_location = "Generator Room"
    assert world.interact_with_systems(player, False) == (False, False)
    assert player.battery_level == 75.0


@pytest.mark.parametrize("keycard, powered, won", [
    (False, True, False), (True, False, False), (True, True, True)
])
def test_exit_requires_keycard_and_power(keycard, powered, won):
    player = Player("Isiah")
    player.current_location = "Emergency Exit"
    if keycard:
        player.add_item(create_keycard())
    assert world.interact_with_systems(player, powered)[1] is won


def test_successful_escape(monkeypatch, capsys):
    responses = iter(["Isiah", "1", "1", "2", "1", "2", "2", "1", "3",
                      "5", "1", "1", "1", "4", "5"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    monkeypatch.setattr(hazard.random, "randint", lambda low, high: 2)
    main.main()
    output = capsys.readouterr().out
    assert "MISSION COMPLETE" in output
    assert "Final health: 100/100" in output
    assert "Final battery: 25.0%" in output


def test_health_depletion_ends_game(capsys):
    player = Player("Isiah")
    player.health = 0
    main.display_ending(player, False)
    assert "Your injuries were too severe" in capsys.readouterr().out


def test_battery_depletion_ends_game(monkeypatch, capsys):
    responses = iter(["Isiah"] + ["1", "1"] * 15)
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    main.main()
    assert "Your flashlight battery is depleted" in capsys.readouterr().out


def test_health_depletion_terminates_play(monkeypatch, capsys):
    responses = iter(["Isiah"] + ["1", "2", "1", "1"] * 6 + ["1", "2"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    monkeypatch.setattr(hazard.random, "randint", lambda low, high: 1)
    main.main()
    assert "Your injuries were too severe" in capsys.readouterr().out
