"""Project Blackout | MS539 - Programming Concepts

Module: main.py
Version: 0.6.0
Purpose: Coordinate the function-based game loop and player interactions.
"""

from pathlib import Path

from persistence import make_save_state, save_game, load_game, restore_world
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


SAVE_PATH = Path(__file__).with_name("savegame.json")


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
    print("6. Save progress")
    print("7. Load progress")
    print("0. Quit game")

    choice = input("\nSelect an action: ").strip()

    while choice not in ["0", "1", "2", "3", "4", "5", "6", "7"]:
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

def run_game() -> None:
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

        elif choice == "6":
            state = make_save_state(player_name, health, battery_level,
                                    current_location, inventory, power_restored, world)
            save_game(SAVE_PATH, state)

        elif choice == "7":
            state = load_game(SAVE_PATH)
            if state is not None:
                player_name = state["player_name"]
                health = state["health"]
                battery_level = state["battery_level"]
                current_location = state["current_location"]
                inventory = state["inventory"]
                power_restored = state["power_restored"]
                world = restore_world(state)

        elif choice == "0":
            quit_game = True

    display_ending(player_name, health, battery_level, won)


def main() -> None:
    """Run the game and handle terminal input closure cleanly."""
    try:
        run_game()
    except (EOFError, KeyboardInterrupt):
        # An input stream can close at any prompt, including nested menus.
        print("\nGame ended: input was closed or interrupted.")


if __name__ == "__main__":
    main()
