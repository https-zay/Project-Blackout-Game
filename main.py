"""Project Blackout | MS539 - Programming Concepts

Module: main.py
Version: 1.0.0
Purpose: Initialize the game and coordinate the main gameplay loop.
"""

from pathlib import Path

from interface import display_dashboard
from persistence import make_save_state, save_game, load_game, restore_game
from player import Player, get_player_name
from world import create_world, interact_with_systems, move_player


SAVE_PATH = Path(__file__).with_name("savegame.json")


# =====================================================================
# User Interface
# =====================================================================

def display_intro() -> None:
    """Introduce the player to the facility and their objective."""
    print("=" * 60)
    print("PROJECT BLACKOUT".center(60))
    print("A Survival Adventure | v1.0.0".center(60))
    print("=" * 60)
    print("\nYou awaken inside an underground research facility.")
    print("The emergency lights flicker as alarms echo around you.")
    print("Objective: Find a keycard and fuse, restore power, and escape.")
    print("Keep your health and flashlight battery above zero.")


def display_menu() -> str:
    """Display available actions and return a valid menu selection."""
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


def display_ending(player: Player, won: bool) -> None:
    """Report the outcome and final survival resources."""
    print("\n" + "=" * 60)
    if won:
        print("MISSION COMPLETE")
        print(f"{player.name}, you successfully escaped the facility!")
    elif player.health == 0:
        print("GAME OVER - Your injuries were too severe.")
    elif player.battery_level == 0:
        print("GAME OVER - Your flashlight battery is depleted.")
    else:
        print("Game ended by player.")
    print(f"Final health: {player.health}/100")
    print(f"Final battery: {player.battery_level:.1f}%")
    print("=" * 60)


# =====================================================================
# Application Coordination
# =====================================================================

def run_game() -> None:
    """Create game objects and coordinate actions until the game ends."""
    display_intro()
    player = Player(get_player_name())
    world = create_world()
    power_restored = False
    won = False
    quit_game = False

    print(f"\nWelcome, {player.name}.")

    # Player and Location objects own their state and behavior. The main
    # loop coordinates them instead of manipulating individual statistics.
    while player.can_continue() and not won and not quit_game:
        room = world[player.current_location]
        display_dashboard(player, room, power_restored)
        choice = display_menu()

        if choice == "1":
            move_player(player, world)
        elif choice == "2":
            room.search(player)
        elif choice == "3":
            player.use_item("Medkit")
        elif choice == "4":
            player.use_item("Spare Battery")
        elif choice == "5":
            power_restored, won = interact_with_systems(player, power_restored)
        elif choice == "6":
            save_game(SAVE_PATH, make_save_state(player, power_restored, world))
        elif choice == "7":
            state = load_game(SAVE_PATH)
            if state is not None:
                player, power_restored, world = restore_game(state)
        elif choice == "0":
            quit_game = True

    display_ending(player, won)


def main() -> None:
    """Handle terminal input closure at any prompt without a traceback."""
    try:
        run_game()
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended: input was closed or interrupted.")


# =====================================================================
# Entry Point
# =====================================================================

if __name__ == "__main__":
    main()
