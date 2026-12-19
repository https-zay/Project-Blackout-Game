"""Project Blackout | MS539 - Programming Concepts

Module: world.py
Version: 0.7.0
Purpose: Define facility locations, navigation, exploration, and system access.
"""

from typing import Optional

from hazard import Hazard
from item import Item, create_fuse, create_keycard, create_medkit, create_spare_battery
from player import Player


# =====================================================================
# Location Model
# =====================================================================

class Location:
    """Represent a room containing connected exits, items, and an optional hazard."""

    def __init__(self, name: str, description: str, exits: list[str],
                 items: list[Item], hazard: Optional[Hazard] = None) -> None:
        self.name = name
        self.description = description
        self.exits = exits
        self.items = items
        self.hazard = hazard
        self.visited = False

    def enter(self, player: Player) -> None:
        """Update the player's location and trigger any associated hazard."""
        player.move_to(self.name)
        self.visited = True
        print(f"\nYou move to the {self.name}.")
        print("Flashlight battery -5 percentage points.")
        if self.hazard is not None:
            self.hazard.apply_effect(player)

    def search(self, player: Player) -> None:
        """Transfer available items to the player and apply the search cost."""
        if not self.items:
            print("\nThere is nothing left to collect here.")
            return

        print("\nYou search the room and discover:")
        for item in self.items:
            player.add_item(item)
            print(f"- {item.name}: {item.description}")

        # Clear the room's inventory to prevent duplicate item collection.
        self.items.clear()
        player.drain_battery(10.0)
        print("Flashlight battery -10 percentage points.")


# =====================================================================
# Facility Construction
# =====================================================================

def create_world() -> dict[str, Location]:
    """Create a fresh facility with five rooms and two distinct hazards."""
    electrical_arc = Hazard(
        "Electrical Arc", "An electrical arc injures you!", 15,
        "You safely navigate the damaged wiring."
    )
    steam_leak = Hazard(
        "Steam Leak", "A burst of steam burns your arm!", 10,
        "You avoid the leaking steam pipe."
    )

    # The dictionary provides fast lookup; each value is a Location object.
    world = {
        "Control Room": Location(
            "Control Room",
            "Dark monitors surround an abandoned workstation.",
            ["Maintenance Room", "Emergency Corridor"], []
        ),
        "Maintenance Room": Location(
            "Maintenance Room",
            "Tools and emergency equipment are scattered about.",
            ["Control Room", "Emergency Corridor"],
            [create_keycard(), create_spare_battery()]
        ),
        "Emergency Corridor": Location(
            "Emergency Corridor",
            "Damaged wiring sparks near a broken supply cabinet.",
            ["Control Room", "Maintenance Room", "Generator Room", "Emergency Exit"],
            [create_fuse(), create_medkit()], electrical_arc
        ),
        "Generator Room": Location(
            "Generator Room",
            "The main generator is offline. A fuse is missing and a pipe is leaking.",
            ["Emergency Corridor"], [], steam_leak
        ),
        "Emergency Exit": Location(
            "Emergency Exit",
            "A reinforced door requires power and a keycard.",
            ["Emergency Corridor"], []
        )
    }
    world["Control Room"].visited = True
    return world


# =====================================================================
# World Interface and Navigation
# =====================================================================

def display_location(room: Location, power_restored: bool) -> None:
    """Show the current room and any relevant change in its condition."""
    print("\n" + "=" * 60)
    print(f"LOCATION: {room.name.upper()}")
    print("-" * 60)
    if room.name == "Generator Room" and power_restored:
        print("The generator is running. Power has been restored.")
        print("The damaged steam pipe is still leaking.")
    else:
        print(room.description)


def move_player(player: Player, world: dict[str, Location]) -> None:
    """Validate the destination before moving the player into a room."""
    destinations = world[player.current_location].exits
    valid_moves = []
    print("\nAvailable routes:")
    for number, destination in enumerate(destinations, 1):
        print(f"{number}. {destination}")
        valid_moves.append(str(number))
    print("0. Cancel")

    # Preserve the validation improvement made during Assignment 3.1.
    move = input("Select a destination: ").strip()
    while move not in valid_moves and move != "0":
        print("Invalid destination. Please try again.")
        move = input("Select a destination: ").strip()
    if move == "0":
        return

    destination = destinations[int(move) - 1]
    world[destination].enter(player)


def interact_with_systems(player: Player, power_restored: bool) -> tuple[bool, bool]:
    """Handle generator repair and exit access; return power and victory state."""
    won = False
    if player.current_location == "Generator Room":
        if power_restored:
            print("The generator is already running.")
        elif player.has_item("Replacement Fuse"):
            # The fuse is consumed, while the keycard remains reusable.
            player.remove_item("Replacement Fuse")
            power_restored = True
            player.drain_battery(5.0)
            print("You replace the fuse and restore facility power!")
        else:
            print("You need a replacement fuse to repair the generator.")
    elif player.current_location == "Emergency Exit":
        if power_restored and player.has_item("Access Keycard"):
            won = True
            print("The keycard is accepted. The exit unlocks!")
        else:
            print("The exit requires restored power and an access keycard.")
    else:
        print("There are no usable facility systems here.")

    return power_restored, won
