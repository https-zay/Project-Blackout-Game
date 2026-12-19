"""Project Blackout | MS539 - Programming Concepts

Module: persistence.py
Version: 0.6.0
Purpose: Save and restore the function-based game state using JSON.
"""

import json
from pathlib import Path
from typing import Optional

from world import create_world


# =====================================================================
# Save-state construction and validation
# =====================================================================

def make_save_state(player_name: str, health: int, battery_level: float,
                    current_location: str, inventory: list,
                    power_restored: bool, world: dict) -> dict:
    """Capture player data and remaining room items without sharing lists."""
    return {
        "player_name": player_name,
        "health": health,
        "battery_level": battery_level,
        "current_location": current_location,
        "inventory": inventory.copy(),
        "power_restored": power_restored,
        "room_items": {name: room["items"].copy() for name, room in world.items()}
    }


def validate_state(state: dict) -> None:
    """Reject malformed saves before they can replace active game state."""
    required = {"player_name", "health", "battery_level", "current_location",
                "inventory", "power_restored", "room_items"}
    if not isinstance(state, dict) or set(state) != required:
        raise ValueError("Save file has missing or unexpected fields.")

    name = state["player_name"]
    health = state["health"]
    battery = state["battery_level"]
    location = state["current_location"]
    world = create_world()
    allowed_items = ["Medkit", "Spare Battery", "Access Keycard", "Replacement Fuse"]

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
    if not isinstance(inventory, list) or any(item not in allowed_items for item in inventory):
        raise ValueError("Invalid inventory.")

    room_items = state["room_items"]
    if not isinstance(room_items, dict) or set(room_items) != set(world):
        raise ValueError("Invalid room data.")
    for name, items in room_items.items():
        # Each room has either its original items or no items after a search.
        if items != [] and items != world[name]["items"]:
            raise ValueError("Invalid remaining room items.")


# =====================================================================
# File operations
# =====================================================================

def save_game(path: Path, state: dict) -> bool:
    """Write valid state to a JSON file; preserve the previous save on failure."""
    path = Path(path)
    temporary = path.with_name(path.name + ".tmp")

    try:
        validate_state(state)
        with temporary.open("w", encoding="utf-8") as file:
            json.dump(state, file, indent=4, allow_nan=False)
        temporary.replace(path)
    except (OSError, ValueError, TypeError) as error:
        print(f"Unable to save game: {error}")
        return False

    print("Game saved.")
    return True


def load_game(path: Path) -> Optional[dict]:
    """Read and validate JSON; return None if the file cannot be loaded."""
    try:
        with Path(path).open("r", encoding="utf-8") as file:
            state = json.load(file)
        validate_state(state)
    except (OSError, ValueError, TypeError) as error:
        print(f"Unable to load game: {error}")
        return None

    print("Game loaded.")
    return state


def restore_world(state: dict) -> dict:
    """Rebuild fixed room data while preserving collected items."""
    world = create_world()
    for name, items in state["room_items"].items():
        world[name]["items"] = items.copy()
    return world
