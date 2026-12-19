"""Project Blackout | MS539 - Programming Concepts

Module: world.py
Version: 0.3.0
Purpose: Define the facility, navigation, hazards and system interactions.
"""

import random


# =====================================================================
# Facility layout and descriptions
# =====================================================================

def create_world() -> dict:
    """Create the facility and its initial locations and items."""
    return {
        "Control Room": {
            "description": "Dark monitors surround an abandoned workstation.",
            "exits": ["Maintenance Room", "Emergency Corridor"],
            "items": [],
            "hazard": False
        },
        "Maintenance Room": {
            "description": "Tools and emergency equipment are scattered about.",
            "exits": ["Control Room", "Emergency Corridor"],
            "items": ["Access Keycard", "Spare Battery"],
            "hazard": False
        },
        "Emergency Corridor": {
            "description": "Damaged wiring sparks near a broken supply cabinet.",
            "exits": ["Control Room", "Maintenance Room",
                      "Generator Room", "Emergency Exit"],
            "items": ["Replacement Fuse", "Medkit"],
            "hazard": True
        },
        "Generator Room": {
            "description": "The main generator is offline. A fuse is missing.",
            "exits": ["Emergency Corridor"],
            "items": [],
            "hazard": False
        },
        "Emergency Exit": {
            "description": "A reinforced door requires power and a keycard.",
            "exits": ["Emergency Corridor"],
            "items": [],
            "hazard": False
        }
    }


def display_location(location: str, world: dict,
                     power_restored: bool) -> None:
    """Display the current location and its description."""
    print("\n" + "=" * 50)
    print(f"LOCATION: {location.upper()}")
    print("-" * 50)

    if location == "Generator Room" and power_restored:
        print("The generator is running. Power has been restored.")
    else:
        print(world[location]["description"])


# =====================================================================
# Navigation, exploration and hazards
# =====================================================================

def generate_event(location: str, world: dict, health: int) -> int:
    """Apply a possible environmental hazard and return updated health."""
    if world[location]["hazard"]:
        if random.randint(1, 3) == 1:
            health = max(0, health - 15)
            print("An electrical arc injures you! Health -15.")
        else:
            print("You safely navigate the damaged wiring.")

    return health


def move_player(location: str, world: dict, health: int,
                battery_level: float) -> tuple[str, int, float]:
    """Display available routes and process the player's movement."""
    destinations = world[location]["exits"]
    valid_moves = []

    print("\nAvailable routes:")

    for number, destination in enumerate(destinations, 1):
        print(f"{number}. {destination}")
        valid_moves.append(str(number))

    print("0. Cancel")
    move = input("Select a destination: ").strip()

    while move not in valid_moves and move != "0":
        print("Invalid destination. Please try again.")
        move = input("Select a destination: ").strip()

    if move == "0":
        return location, health, battery_level

    location = destinations[int(move) - 1]
    battery_level = max(0.0, battery_level - 5.0)

    print(f"\nYou move to the {location}.")
    health = generate_event(location, world, health)

    return location, health, battery_level


def search_room(location: str, world: dict, inventory: list,
                battery_level: float) -> float:
    """Transfer available room items into the player's inventory."""
    items = world[location]["items"]

    if items:
        print("\nYou search the room and discover:")

        for item in items:
            print(f"- {item}")
            inventory.append(item)

        items.clear()
        battery_level = max(0.0, battery_level - 10.0)

        print("Flashlight battery -10 percentage points.")
    else:
        print("\nThere is nothing left to collect here.")

    return battery_level


# =====================================================================
# Critical systems and mission completion
# =====================================================================

def interact_with_systems(location: str, inventory: list,
                          power_restored: bool,
                          battery_level: float) -> tuple[bool, bool, float]:
    """Process generator repairs and emergency exit access."""
    won = False

    if location == "Generator Room":
        if power_restored:
            print("The generator is already running.")

        elif "Replacement Fuse" in inventory:
            inventory.remove("Replacement Fuse")
            power_restored = True
            battery_level = max(0.0, battery_level - 5.0)

            print("You replace the fuse and restore facility power!")

        else:
            print("You need a replacement fuse to repair the generator.")

    elif location == "Emergency Exit":
        if power_restored and "Access Keycard" in inventory:
            won = True
            print("The keycard is accepted. The exit unlocks!")
        else:
            print("The exit requires restored power and an access keycard.")

    else:
        print("There are no usable facility systems here.")

    return power_restored, won, battery_level
