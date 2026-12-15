"""Project Blackout | MS539 - Programming Concepts

Module: player.py
Version: 0.4.0
Purpose: Manage player state, movement costs, inventory, and survival resources.
"""

from item import Item, create_medkit


# =====================================================================
# Player Model
# =====================================================================

class Player:
    """Represent the survivor and manage changes to their game state."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.health = 100
        self.battery_level = 75.0
        self.current_location = "Control Room"
        self.inventory: list[Item] = [create_medkit(), create_medkit()]

    # Survival resources ------------------------------------------------

    def take_damage(self, amount: int) -> None:
        """Reduce health without allowing it to fall below zero."""
        self.health = max(0, self.health - amount)

    def restore_health(self, amount: int) -> None:
        """Restore health without exceeding the maximum of 100."""
        self.health = min(100, self.health + amount)

    def drain_battery(self, amount: float) -> None:
        """Consume flashlight power without allowing a negative balance."""
        self.battery_level = max(0.0, self.battery_level - amount)

    def restore_battery(self, amount: float) -> None:
        """Recharge the flashlight without exceeding full capacity."""
        self.battery_level = min(100.0, self.battery_level + amount)

    def can_continue(self) -> bool:
        """Return whether the player has enough resources to keep playing."""
        return self.health > 0 and self.battery_level > 0

    # Movement and inventory --------------------------------------------

    def move_to(self, destination: str) -> None:
        """Move to a validated destination and apply the travel cost."""
        self.current_location = destination
        self.drain_battery(5.0)

    def add_item(self, item: Item) -> None:
        """Add a collected item object to the player's inventory."""
        self.inventory.append(item)

    def has_item(self, name: str) -> bool:
        """Return whether the player possesses an item with the given name."""
        return any(item.name == name for item in self.inventory)

    def remove_item(self, name: str) -> bool:
        """Remove one matching item, returning whether it was found."""
        for item in self.inventory:
            if item.name == name:
                self.inventory.remove(item)
                return True
        return False

    def use_item(self, name: str) -> None:
        """Apply an item's effect and consume it only when successfully used."""
        for item in self.inventory:
            if item.name == name:
                if item.apply_to(self):
                    self.inventory.remove(item)
                return
        print(f"You do not have a {name.lower()}.")


# =====================================================================
# Player Interface
# =====================================================================

def get_player_name() -> str:
    """Request a nonempty player name before starting the game."""
    name = input("\nEnter your name: ").strip()
    while not name:
        name = input("Please enter your name: ").strip()
    return name


def display_status(player: Player, power_restored: bool) -> None:
    """Display current resources, facility power, and inventory names."""
    print(f"\nHealth:         {player.health}/100")
    print(f"Flashlight:     {player.battery_level:.1f}%")
    print(f"Power restored: {'Yes' if power_restored else 'No'}")
    # Inventory stores objects; only their names are needed for the interface.
    names = [item.name for item in player.inventory]
    print("Inventory:      " + (", ".join(names) if names else "Empty"))
