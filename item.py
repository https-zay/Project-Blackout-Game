"""Project Blackout | MS539 - Programming Concepts

Module: item.py
Version: 0.7.0
Purpose: Define collectible items and their effects during gameplay.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from player import Player


# =====================================================================
# Item Model
# =====================================================================

class Item:
    """Represent an inventory item with a category and gameplay effect."""

    def __init__(self, name: str, description: str, category: str,
                 value: float = 0.0) -> None:
        self.name = name
        self.description = description
        self.category = category
        self.value = value

    def apply_to(self, player: "Player") -> bool:
        """Apply a consumable's effect; return True if it should be removed."""
        if self.category == "medical":
            if player.health == 100:
                print("Your health is already full.")
                return False
            player.restore_health(int(self.value))
            print(f"You use a medkit. Health: {player.health}/100.")
            return True

        if self.category == "battery":
            if player.battery_level == 100.0:
                print("Your flashlight battery is already full.")
                return False
            player.restore_battery(self.value)
            print(f"Battery restored to {player.battery_level:.1f}%.")
            return True

        print(f"{self.name} must be used at the appropriate facility system.")
        return False


# =====================================================================
# Item Factory Functions
# =====================================================================
# Return new instances so separate items do not share mutable state.

def create_medkit() -> Item:
    """Create a medkit that restores up to 30 health points."""
    return Item("Medkit", "Restores 30 health points.", "medical", 30)


def create_spare_battery() -> Item:
    """Create a battery that restores up to 40 percentage points."""
    return Item("Spare Battery", "Recharges the flashlight.", "battery", 40.0)


def create_keycard() -> Item:
    """Create the access credential required to unlock the exit."""
    return Item("Access Keycard", "Unlocks the powered emergency exit.", "key")


def create_fuse() -> Item:
    """Create a replacement fuse required to repair the generator."""
    return Item("Replacement Fuse", "Required to repair the generator.", "tool")
