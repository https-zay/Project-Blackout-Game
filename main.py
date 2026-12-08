import random

# Project Blackout - MS539
# Version 0.2.0

print("=" * 50)
print("                 PROJECT BLACKOUT")
print("                A Survival Adventure")
print("=" * 50)
print("\nYou awaken inside an underground research facility.")
print("The emergency lights flicker as alarms echo around you.")
print("Objective: Restore critical systems and escape.")

player_name = input("\nEnter your name: ").strip()
while not player_name:
    player_name = input("Please enter your name: ").strip()

health = 100
battery_level = 75.0
current_location = "Control Room"
inventory = ["Medkit", "Medkit"]
power_restored = False
won = False
quit_game = False

# Each room contains a description, connected rooms and items.
world = {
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

print(f"\nWelcome, {player_name}.")

# Main game loop
while health > 0 and battery_level > 0 and not won and not quit_game:
    room = world[current_location]

    print("\n" + "=" * 50)
    print(f"LOCATION: {current_location.upper()}")
    print("-" * 50)

    if current_location == "Generator Room" and power_restored:
        print("The generator is running. Power has been restored.")
    else:
        print(room["description"])

    print(f"\nHealth: {health}/100")
    print(f"Flashlight: {battery_level:.1f}%")
    print(f"Power restored: {power_restored}")
    print("Inventory: " + (", ".join(inventory) if inventory else "Empty"))

    print("\n1. Move to another room")
    print("2. Search the area")
    print("3. Use a medkit")
    print("4. Use a spare battery")
    print("5. Interact with facility systems")
    print("0. Quit game")

    choice = input("\nSelect an action: ").strip()

    if choice == "1":
        destinations = room["exits"]
        valid_moves = []

        print("\nAvailable routes:")
        for number, destination in enumerate(destinations, 1):
            print(f"{number}. {destination}")
            valid_moves.append(str(number))

        print("0. Cancel")
        move = input("Select a destination: ").strip()

        if move == "0":
            continue
        elif move not in valid_moves:
            print("Invalid destination. Please try again.")
            continue

        current_location = destinations[int(move) - 1]
        battery_level -= 5.0
        print(f"\nYou move to the {current_location}.")

        # A random hazard can occur when entering the corridor.
        if world[current_location]["hazard"]:
            if random.randint(1, 3) == 1:
                health -= 15
                print("An electrical arc injures you! Health -15.")
            else:
                print("You safely navigate the damaged wiring.")

    elif choice == "2":
        if room["items"]:
            print("\nYou search the room and discover:")
            for item in room["items"]:
                print(f"- {item}")
                inventory.append(item)

            room["items"].clear()
            battery_level -= 10.0
            print("Flashlight battery -10 percentage points.")
        else:
            print("\nThere is nothing left to collect here.")

    elif choice == "3":
        if "Medkit" not in inventory:
            print("You do not have any medkits.")
        elif health == 100:
            print("Your health is already full.")
        else:
            inventory.remove("Medkit")
            health = min(100, health + 30)
            print(f"You use a medkit. Health: {health}/100.")

    elif choice == "4":
        if "Spare Battery" not in inventory:
            print("You do not have a spare battery.")
        elif battery_level == 100:
            print("Your flashlight battery is already full.")
        else:
            inventory.remove("Spare Battery")
            battery_level = min(100.0, battery_level + 40.0)
            print(f"Battery restored to {battery_level:.1f}%.")

    elif choice == "5":
        if current_location == "Generator Room":
            if power_restored:
                print("The generator is already running.")
            elif "Replacement Fuse" in inventory:
                inventory.remove("Replacement Fuse")
                power_restored = True
                battery_level -= 5.0
                print("You replace the fuse and restore facility power!")
            else:
                print("You need a replacement fuse to repair the generator.")

        elif current_location == "Emergency Exit":
            if power_restored and "Access Keycard" in inventory:
                won = True
                print("The keycard is accepted. The exit unlocks!")
            else:
                print("The exit requires restored power and an access keycard.")
        else:
            print("There are no usable facility systems here.")

    elif choice == "0":
        quit_game = True

    else:
        print("Invalid selection. Please try again.")

    health = max(0, health)
    battery_level = max(0.0, battery_level)

# Game ending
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
