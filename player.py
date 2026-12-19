"""Project Blackout | MS539 - Programming Concepts

Module: player.py
Version: 0.6.0
Purpose: Manage player input, status, inventory and survival resources.
"""


# =====================================================================
# Player initialization and status
# =====================================================================

def get_player_name() -> str:
    """Request a nonempty name from the player."""
    player_name = input("\nEnter your name: ").strip()

    while not player_name:
        player_name = input("Please enter your name: ").strip()

    return player_name


def display_status(health: int, battery_level: float,
                   inventory: list, power_restored: bool) -> None:
    """Display the player's current resources and inventory."""
    print(f"\nHealth: {health}/100")
    print(f"Flashlight: {battery_level:.1f}%")
    print(f"Power restored: {power_restored}")

    if inventory:
        print("Inventory: " + ", ".join(inventory))
    else:
        print("Inventory: Empty")


# =====================================================================
# Survival resources
# =====================================================================

def use_medkit(health: int, inventory: list) -> int:
    """Consume a medkit and restore health without exceeding 100."""
    if "Medkit" not in inventory:
        print("You do not have any medkits.")

    elif health == 100:
        print("Your health is already full.")

    else:
        inventory.remove("Medkit")
        health = min(100, health + 30)

        print(f"You use a medkit. Health: {health}/100.")

    return health


def use_battery(battery_level: float, inventory: list) -> float:
    """Consume a spare battery and restore flashlight power."""
    if "Spare Battery" not in inventory:
        print("You do not have a spare battery.")

    elif battery_level == 100.0:
        print("Your flashlight battery is already full.")

    else:
        inventory.remove("Spare Battery")
        battery_level = min(100.0, battery_level + 40.0)

        print(f"Battery restored to {battery_level:.1f}%.")

    return battery_level
