"""Project Blackout | MS539 - Programming Concepts

Module: test_persistence.py
Version: 0.6.0
Purpose: Verify JSON persistence, room restoration and invalid file handling.
"""

import json

import pytest

import main
from persistence import make_save_state, save_game, load_game, restore_world
from world import create_world, search_room


# =====================================================================
# Round-trip and invalid saves
# =====================================================================

@pytest.fixture
def saved_state():
    world = create_world()
    inventory = ["Medkit"]
    charge = search_room("Maintenance Room", world, inventory, 75.0)
    return make_save_state("Isiah", 80, charge, "Maintenance Room", inventory,
                           False, world)


def test_save_and_load_restore_state(tmp_path, saved_state):
    path = tmp_path / "savegame.json"
    assert save_game(path, saved_state) is True
    assert path.exists()
    loaded = load_game(path)
    assert loaded == saved_state
    assert loaded["health"] == 80
    assert loaded["battery_level"] == 65.0
    assert loaded["current_location"] == "Maintenance Room"
    assert "Access Keycard" in loaded["inventory"]
    assert restore_world(loaded)["Maintenance Room"]["items"] == []


def test_missing_file_returns_none(tmp_path):
    assert load_game(tmp_path / "missing.json") is None


def test_invalid_json_returns_none(tmp_path):
    path = tmp_path / "savegame.json"
    path.write_text("{ broken json", encoding="utf-8")
    assert load_game(path) is None


@pytest.mark.parametrize("field, value", [
    ("health", -1),
    ("battery_level", 101),
    ("current_location", "Unknown Room"),
    ("inventory", ["Unknown Item"]),
    ("power_restored", "yes"),
    ("room_items", {}),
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
    assert save_game(path, saved_state) is False
    assert path.read_bytes() == original


# =====================================================================
# Save/load integration with the main loop
# =====================================================================

def test_menu_save_load_preserves_collected_items(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(main, "SAVE_PATH", tmp_path / "savegame.json")
    # Collect the keycard, save, move away, load, search again, quit.
    responses = iter(["Isiah", "1", "1", "2", "6", "1", "1", "7", "2", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    main.main()

    output = capsys.readouterr().out
    assert "Game saved." in output
    assert "Game loaded." in output
    assert "There is nothing left to collect here." in output
    assert "Final battery: 60.0%" in output
    assert load_game(main.SAVE_PATH)["current_location"] == "Maintenance Room"
