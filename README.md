# Project Blackout

**MS539 - Programming Concepts | Core Developer Track | v0.4.0**

A Python-based adventure and survival game developed for the University of Advancing Technology.

## Project Description

Project Blackout takes place within an underground research facility that has experienced a catastrophic failure of its critical infrastructure. The player assumes the role of a cybersecurity specialist who must explore the facility, manage resources, restore critical systems, and ultimately find a way to escape.

## Development Track

Core Developer Track

## Current Version

v0.4.0 - Object-Oriented Game Model

## Current Features

- Five interconnected locations with descriptions, exits, items, and hazards.
- Continuous gameplay loop with interactive navigation.
- Player health, flashlight battery, and inventory management.
- Collectible item objects: medkits, spare batteries, an access keycard, and a replacement fuse.
- Two environmental hazard objects: an electrical arc and a steam leak.
- Random encounters, generator repair, and emergency exit access.
- Functional win, lose, and quit conditions.
- Input validation that allows the player to retry invalid selections.
- Modular architecture with classes, functions, type hints, and docstrings.

## Project Structure

```text
project-blackout/
├── main.py
├── player.py
├── item.py
├── hazard.py
├── world.py
├── README.md
└── .gitignore
```

| File | Responsibility |
| --- | --- |
| `main.py` | Application entry point, menus, and gameplay coordination. |
| `player.py` | Player class, survival resources, inventory management, and status display. |
| `item.py` | Item class, consumable effects, and functions that create items. |
| `hazard.py` | Hazard class and randomized environmental effects. |
| `world.py` | Location class, world creation, movement, exploration, and facility interactions. |
| `README.md` | Project documentation, controls, development history, and limitations. |
| `.gitignore` | Excludes local Python, environment, and editor files from Git. |

## Object Model

### Player

Represents the player character and maintains the player's name, health, flashlight battery, current location, and inventory. Methods handle movement, damage, healing, battery consumption, item collection, and item usage.

### Item

Represents collectible objects using a name, description, category, and effect value. Consumable items can modify the Player object's health or battery. The access keycard and replacement fuse enable facility interactions.

### Hazard

Represents an environmental threat with a name, description, damage amount, and safe encounter message. The `apply_effect()` method randomly determines whether a threat damages the player. The electrical arc and steam leak are separate Hazard instances with different damage amounts.

### Location

Represents a room with a name, description, connected exits, item objects, an optional hazard object, and visited status. Its methods manage room entry and searching, including transferring items into the player's inventory.

### Object Relationships

The Player object contains a list of Item objects. Each Location object contains its own available Item objects and can contain a Hazard object. Locations transfer items to the Player when searched, and hazards interact with the Player through damage methods. The world dictionary organizes Location objects by name. The game loop coordinates these objects and tracks facility power and the mission outcome.

Composition is used because the relationships between these objects naturally fit the game. Inheritance has not been added because the current Core Developer design does not require a shared class hierarchy.

## Game Controls

| Input | Action |
| --- | --- |
| 1 | Move to another room. |
| 2 | Search the current room. |
| 3 | Use a medkit. |
| 4 | Use a spare battery. |
| 5 | Interact with facility systems. |
| 0 | Quit the game. |

Movement options depend on the current location. Entering 0 in the destination menu cancels movement. Invalid selections prompt the player to try again without consuming resources.

## Game Objective

Find an access keycard and a replacement fuse, restore power to the facility, and unlock the emergency exit. The player loses if health or flashlight battery reaches zero.

The player begins with 100 health, 75% battery, and two medkits. Movement costs five battery percentage points, successful searches cost ten, and generator repair costs five. Medkits restore up to 30 health points; spare batteries restore up to 40 battery percentage points. Each hazardous room entry has a one-in-three chance of injury: electrical arcs cause 15 damage and steam leaks cause 10 damage.

## Requirements

- Python 3.9 or newer.
- No external dependencies. The game uses Python's standard library.

## Running the Program

Open the project folder in Visual Studio Code and run:

```powershell
python main.py
```

Windows users may also run `py main.py` if Python is available through the Python launcher.

## Known Limitations

- The game contains five locations and uses a command-line interface.
- Random encounters are limited to two environmental hazards.
- Game progress is not saved between sessions.
- Automated tests are not yet part of the repository.
- There is no graphical user interface or external library integration.

## Planned Development

Future milestones will focus on persistent game state, save/load functionality, error handling, automated testing, external integration, and general improvements to gameplay and reliability.

## Version History

### v0.4.0 - Object-Oriented Game Model

- Introduced Player, Item, Hazard, and Location classes.
- Replaced string-only inventory entries with item objects.
- Replaced room dictionaries with interacting Location objects.
- Moved resource and inventory behavior into appropriate classes.
- Added a second environmental hazard in the Generator Room.
- Retained the original controls, game world, and completion conditions.
- Added consistent module headers and organized section comments.

### v0.3.0 - Functions and Modular Architecture

- Refactored the game into three Python files.
- Introduced reusable functions, parameters, return values, type hints, and docstrings.
- Improved variable scope and input validation.

### v0.2.0 - Game World and Survival Mechanics

- Introduced five interconnected locations and a continuous game loop.
- Added inventory, resource management, random hazards, and functional game endings.

### v0.1.0 - Initial Prototype

- Established the game concept, player information, statistics, and initial exploration decisions.

## Debugging Report (Assignment 3.1)

**Problem Identified:** In the previous version of the game, entering an invalid destination during player movement caused the main menu to be presented again instead of prompting for a valid answer. Although this did not cause the program to crash, it interrupted navigation.

**Debugging Process:** I placed a breakpoint within the main gameplay loop in `main.py` and selected option 1 to initiate player movement. I continued stepping through the program until I entered an invalid destination and then stepped through the input validation logic.

**Resolution:** The movement validation logic was reorganized into a while loop that continuously prompts the player until a valid destination is selected or movement is canceled.

**Verification:** I continued stepping through the program until the end of the input validation process to ensure that the new loop worked as intended. This allowed me to verify that invalid input was handled without unnecessarily returning to the main menu.

## Development Environment

Python, Visual Studio Code, Git, and GitHub.

## Author

Isiah Torres

University of Advancing Technology
