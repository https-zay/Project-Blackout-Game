"""Project Blackout | MS539 - Programming Concepts

Module: test_persistence.py
Version: 1.0.0
Purpose: Verify round-trip object restoration and malformed save handling.
"""

import json
from pathlib import Path

import pytest

import main
from persistence import make_save_state, save_game, load_game, restore_game
from player import Player
from world import create_world


# =====================================================================
# Save validation and round-trip object restoration
# =====================================================================

@pytest.fixture
def saved_state():
    world = create_world()
    player = Player("Isiah")
    player.health = 80
    world["Maintenance Room"].enter(player)
    world["Maintenance Room"].search(player)
    return make_save_state(player, False, world)


def test_save_and_load_restore_state(tmp_path, saved_state):
    path = tmp_path / "savegame.json"
    assert save_game(path, saved_state)
    loaded = load_game(path)
    assert loaded == saved_state
    player, power, world = restore_game(loaded)
    assert player.health == 80
    assert player.battery_level == 60.0
    assert player.current_location == "Maintenance Room"
    assert player.has_item("Access Keycard")
    assert not world["Maintenance Room"].items
    assert world["Maintenance Room"].visited
    assert power is False


def test_older_save_without_visited_rooms(saved_state):
    del saved_state["visited_rooms"]
    player, _, world = restore_game(saved_state)
    assert world[player.current_location].visited
    assert player.has_item("Access Keycard")


def test_missing_file_returns_none(tmp_path):
    assert load_game(tmp_path / "missing.json") is None


def test_invalid_json_returns_none(tmp_path):
    path = tmp_path / "savegame.json"
    path.write_text("{ broken json", encoding="utf-8")
    assert load_game(path) is None


@pytest.mark.parametrize("field, value", [
    ("health", -1), ("battery_level", 101),
    ("current_location", "Unknown Room"), ("inventory", ["Unknown Item"]),
    ("inventory", [{}]), ("power_restored", "yes"), ("room_items", {}),
    ("visited_rooms", []), ("battery_level", float("nan")),
])
def test_invalid_save_fields_are_rejected(tmp_path, saved_state, field, value):
    path = tmp_path / "savegame.json"
    saved_state[field] = value
    path.write_text(json.dumps(saved_state), encoding="utf-8")
    assert load_game(path) is None


def test_invalid_save_preserves_previous_file(tmp_path, saved_state):
    path = tmp_path / "savegame.json"
    assert save_game(path, saved_state)
    original = path.read_bytes()
    saved_state["health"] = -10
    assert not save_game(path, saved_state)
    assert path.read_bytes() == original


def test_unwritable_destination_is_handled(tmp_path, saved_state):
    assert not save_game(tmp_path / "missing-folder" / "save.json", saved_state)


# =====================================================================
# Gameplay integration
# =====================================================================

def test_menu_save_load_preserves_collected_items(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(main, "SAVE_PATH", tmp_path / "savegame.json")
    responses = iter(["Isiah", "1", "1", "2", "6", "1", "1", "7", "2", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    main.main()
    output = capsys.readouterr().out
    assert "Game saved." in output
    assert "Game loaded." in output
    assert "There is nothing left to collect here." in output
    assert "Final battery: 60.0%" in output
    assert load_game(main.SAVE_PATH)["current_location"] == "Maintenance Room"


def test_replace_failure_preserves_save_and_removes_temporary_file(
    tmp_path, saved_state, monkeypatch
):
    path = tmp_path / "savegame.json"
    assert save_game(path, saved_state)
    original = path.read_bytes()
    saved_state["health"] = 70

    def fail_replace(self, target):
        raise PermissionError("Simulated replacement failure")

    monkeypatch.setattr(Path, "replace", fail_replace)
    assert not save_game(path, saved_state)
    assert path.read_bytes() == original
    assert list(tmp_path.glob("*.tmp")) == []


def test_progress_survives_separate_game_sessions(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(main, "SAVE_PATH", tmp_path / "savegame.json")
    first_session = iter(["Isiah", "1", "1", "2", "6", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(first_session))
    main.main()

    second_session = iter(["New Player", "7", "2", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(second_session))
    capsys.readouterr()
    main.main()
    output = capsys.readouterr().out
    assert "Game loaded." in output
    assert "Isiah" in output
    assert "Maintenance Room" in output
    assert "There is nothing left to collect here." in output
    assert "Final battery: 60.0%" in output


def test_corrupt_save_does_not_replace_active_game(tmp_path, monkeypatch, capsys):
    path = tmp_path / "savegame.json"
    path.write_text("not JSON", encoding="utf-8")
    monkeypatch.setattr(main, "SAVE_PATH", path)
    responses = iter(["Isiah", "1", "1", "7", "2", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    main.main()
    output = capsys.readouterr().out
    assert "Unable to load game" in output
    assert "Access Keycard" in output
    assert "Final battery: 60.0%" in output
