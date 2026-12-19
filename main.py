"""Project Blackout | MS539 - Programming Concepts

Module: main.py
Version: 0.3.0
Purpose: Coordinate the function-based game loop and player interactions.
"""

from world import (
    create_world,
    display_location,
    move_player,
    search_room,
    interact_with_systems
)

from player import (
    get_player_name,
    display_status,
    use_medkit,
    use_battery
)


# =====================================================================
# User interface
# =====================================================================

def display_intro() -> None:
    """Introduce the player to the facility and game objective."""
    print("=" * 50)
    print("                 PROJECT BLACKOUT")
    print("                A Survival Adventure")
    print("=" * 50)

    print("\nYou awaken inside an underground research facility.")
    print("The emergency lights flicker as alarms echo around you.")
    print("Objective: Restore critical systems and escape.")


def display_menu() -> str:
    """Display available actions and request a valid selection."""
    print("\n1. Move to another room")
    print("2. Search the area")
    print("3. Use a medkit")
    print("4. Use a spare battery")
    print("5. Interact with facility systems")
    print("0. Quit game")

    choice = input("\nSelect an action: ").strip()

    while choice not in ["0", "1", "2", "3", "4", "5"]:
        print("Invalid selection. Please try again.")
        choice = input("Select an action: ").strip()

    return choice


def display_ending(player_name: str, health: int,
                   battery_level: float, won: bool) -> None:
    """Display the final outcome and remaining player resources."""
    print("\n" + "=" * 50)

    if won:
        print("MISSION COMPLETE")
        print(f"{player_name}, you successfully escaped the facility!")

    elif health == 0:
        print("GAME OVER - Your injuries were too severe.")

    elif battery_level == 0:
        print("GAME OVER - Your flashlight battery is depleted.")

    else:
        print("Game ended by player.")

    print(f"Final health: {health}/100")
    print(f"Final battery: {battery_level:.1f}%")
    print("=" * 50)


# =====================================================================
# Application coordination
# =====================================================================

def main() -> None:
    """Initialize game state and coordinate the main gameplay loop."""
    display_intro()

    player_name = get_player_name()
    health = 100
    battery_level = 75.0
    current_location = "Control Room"
    inventory = ["Medkit", "Medkit"]
    power_restored = False
    won = False
    quit_game = False

    world = create_world()

    print(f"\nWelcome, {player_name}.")

    while health > 0 and battery_level > 0 and not won and not quit_game:

        display_location(current_location, world, power_restored)
        display_status(health, battery_level, inventory, power_restored)

        choice = display_menu()

        if choice == "1":
            current_location, health, battery_level = move_player(
                current_location, world, health, battery_level
            )

        elif choice == "2":
            battery_level = search_room(
                current_location, world, inventory, battery_level
            )

        elif choice == "3":
            health = use_medkit(health, inventory)

        elif choice == "4":
            battery_level = use_battery(battery_level, inventory)

        elif choice == "5":
            power_restored, won, battery_level = interact_with_systems(
                current_location, inventory, power_restored, battery_level
            )

        elif choice == "0":
            quit_game = True

    display_ending(player_name, health, battery_level, won)


if __name__ == "__main__":
    main()
