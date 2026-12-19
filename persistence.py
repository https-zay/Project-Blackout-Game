"""Project Blackout | MS539 - Programming Concepts

Module: persistence.py
Version: 1.0.0
Purpose: Safely serialize and restore player and location objects using JSON.
"""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Optional

from item import create_fuse, create_keycard, create_medkit, create_spare_battery
from player import Player
from world import Location, create_world


# =====================================================================
# Save-State Construction and Validation
# =====================================================================

ITEM_FACTORIES = {
    "Medkit": create_medkit,
    "Spare Battery": create_spare_battery,
    "Access Keycard": create_keycard,
    "Replacement Fuse": create_fuse,
}


def make_save_state(player: Player, power_restored: bool,
                    world: dict[str, Location]) -> dict:
    """Capture mutable gameplay state using JSON-compatible values."""
    return {
        "player_name": player.name,
        "health": player.health,
        "battery_level": player.battery_level,
        "current_location": player.current_location,
        "inventory": [item.name for item in player.inventory],
        "power_restored": power_restored,
        "room_items": {
            name: [item.name for item in room.items]
            for name, room in world.items()
        },
        "visited_rooms": [name for name, room in world.items() if room.visited],
    }


def validate_state(state: dict) -> None:
    """Reject malformed saves; also accept the older function-based format."""
    required = {"player_name", "health", "battery_level", "current_location",
                "inventory", "power_restored", "room_items"}
    if not isinstance(state, dict) or not required <= set(state):
        raise ValueError("Save file has missing fields.")
    if set(state) - required - {"visited_rooms"}:
        raise ValueError("Save file has unexpected fields.")

    name = state["player_name"]
    health = state["health"]
    battery = state["battery_level"]
    location = state["current_location"]
    world = create_world()

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Invalid player name.")
    if type(health) is not int or not 1 <= health <= 100:
        raise ValueError("Invalid health.")
    if type(battery) not in (int, float) or not 0 < battery <= 100:
        raise ValueError("Invalid battery level.")
    if not isinstance(location, str) or location not in world:
        raise ValueError("Invalid location.")
    if type(state["power_restored"]) is not bool:
        raise ValueError("Invalid facility power state.")

    inventory = state["inventory"]
    if not isinstance(inventory, list) or any(
        not isinstance(item, str) or item not in ITEM_FACTORIES
        for item in inventory
    ):
        raise ValueError("Invalid inventory.")

    room_items = state["room_items"]
    if not isinstance(room_items, dict) or set(room_items) != set(world):
        raise ValueError("Invalid room data.")
    for room_name, items in room_items.items():
        original_items = [item.name for item in world[room_name].items]
        if items != [] and items != original_items:
            raise ValueError("Invalid remaining room items.")

    if "visited_rooms" in state:
        visited = state["visited_rooms"]
        if not isinstance(visited, list) or any(
            not isinstance(room, str) or room not in world for room in visited
        ) or location not in visited:
            raise ValueError("Invalid visited locations.")


# =====================================================================
# File Operations and Object Restoration
# =====================================================================

def save_game(path: Path, state: dict) -> bool:
    """Write a valid save without overwriting the old file on failure."""
    path = Path(path)
    temporary = None
    try:
        validate_state(state)
        # Keep the temporary file in the save directory for atomic replacement.
        # Close it before replacing the target so this also works on Windows.
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent,
            prefix=path.name + ".", suffix=".tmp", delete=False
        ) as file:
            temporary = Path(file.name)
            json.dump(state, file, indent=4, allow_nan=False)
        temporary.replace(path)
    except (OSError, ValueError, TypeError) as error:
        print(f"Unable to save game: {error}")
        return False
    finally:
        if temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except OSError as error:
                print(f"Unable to remove temporary save: {error}")
    print("Game saved.")
    return True


def load_game(path: Path) -> Optional[dict]:
    """Read and validate a save before changing the active game."""
    try:
        with Path(path).open("r", encoding="utf-8") as file:
            state = json.load(file)
        validate_state(state)
    except (OSError, ValueError, TypeError) as error:
        print(f"Unable to load game: {error}")
        return None
    print("Game loaded.")
    return state


def restore_game(state: dict) -> tuple[Player, bool, dict[str, Location]]:
    """Rebuild fresh objects from a validated save, including collected items."""
    validate_state(state)
    player = Player(state["player_name"])
    player.health = state["health"]
    player.battery_level = float(state["battery_level"])
    player.current_location = state["current_location"]
    player.inventory = [ITEM_FACTORIES[name]() for name in state["inventory"]]

    world = create_world()
    visited = state.get("visited_rooms", ["Control Room", player.current_location])
    for name, room in world.items():
        room.items = [ITEM_FACTORIES[item]() for item in state["room_items"][name]]
        room.visited = name in visited
    return player, state["power_restored"], world
