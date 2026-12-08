# Project Blackout
# MS539 - Programming Concepts
# Version 0.1.0

# Game introduction
print("=" * 50)
print("                 PROJECT BLACKOUT")
print("                A Survival Adventure")
print("=" * 50)

print("\nFACILITY STATUS")
print("Power: OFFLINE")
print("Emergency Power: ACTIVE")
print("Communications: LOST")

print("\nYou awaken inside an underground research facility.")
print("The emergency lights are flickering, and an alarm")
print("can be heard throughout the facility.")

print("\nObjective: Restore critical systems and escape.")

# Player information
player_name = input("\nEnter your name: ").strip()

while player_name == "":
    player_name = input("Please enter your name: ").strip()

# Initial player state
health = 100
battery_level = 75.0
medical_supplies = 2
has_keycard = False
current_location = "Control Room"

print(f"\nWelcome, {player_name}.")

# Display initial player status
print("\n" + "=" * 50)
print("PLAYER STATUS")
print("-" * 50)
print(f"Health:           {health}/100")
print(f"Battery:          {battery_level:.1f}%")
print(f"Medical Supplies: {medical_supplies}")
print(f"Access Keycard:   {has_keycard}")
print(f"Location:         {current_location}")
print("=" * 50)

# First encounter
print("\nYou notice two possible routes out of the control room.")
print("The maintenance room may contain useful equipment,")
print("while the emergency corridor leads deeper into the facility.")

print("\nWhat would you like to do?")
print("1. Search the maintenance room")
print("2. Enter the emergency corridor")

choice = input("\nEnter your choice: ").strip()

# Validate the player's decision
while choice != "1" and choice != "2":
    print("Invalid choice. Please select 1 or 2.")
    choice = input("Enter your choice: ").strip()

# Process the player's decision
if choice == "1":
    current_location = "Maintenance Room"
    has_keycard = True
    battery_level -= 10.0

    print("\nYou enter the maintenance room and discover")
    print("an access keycard near an abandoned workstation.")
    print("Searching the dark room drains your flashlight battery.")
    print("\nKeycard acquired!")
    print("Battery: -10 percentage points")

elif choice == "2":
    current_location = "Emergency Corridor"
    health -= 15
    battery_level -= 5.0

    print("\nYou enter the emergency corridor and encounter")
    print("damaged electrical wiring. You manage to get past")
    print("the hazard, but sustain minor injuries.")
    print("\nHealth: -15")
    print("Battery: -5 percentage points")

# Display updated player status
print("\n" + "=" * 50)
print("UPDATED PLAYER STATUS")
print("-" * 50)
print(f"Player:           {player_name}")
print(f"Health:           {health}/100")
print(f"Battery:          {battery_level:.1f}%")
print(f"Medical Supplies: {medical_supplies}")
print(f"Access Keycard:   {has_keycard}")
print(f"Location:         {current_location}")
print("=" * 50)

print("\nYour journey through the facility has only begun.")
print("To be continued...")
print("\nEnd of Prototype - v0.1.0")
