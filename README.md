# Project Blackout

A Python-based adventure and survival game developed
for MS539 - Programming Concepts at the University
of Advancing Technology.

## Project Description

Project Blackout takes place within an underground
research facility that has experienced a catastrophic
failure of its critical infrastructure.

The player assumes the role of a cybersecurity
specialist who must explore the facility, manage
available resources, restore critical systems,
and ultimately find a way to escape.

## Development Track

Core Developer Track

## Current Version

v0.2.0 - Game World and Survival Mechanics

## Current Features

- Five interconnected locations
- Continuous gameplay loop
- Room exploration and movement
- Player health and battery management
- Inventory and collectible items
- Medical kits and replacement batteries
- Random environmental hazards
- Generator repair and access control
- Functional win and lose conditions
- Basic input validation
- Formatted command-line interface

## Game Controls

The player interacts with the game by entering
the number corresponding to their desired action.

| Input | Action |
|-------|--------|
| 1 | Move to another room |
| 2 | Search the current room |
| 3 | Use a medkit |
| 4 | Use a spare battery |
| 5 | Interact with facility systems |
| 0 | Quit the game |

Movement options depend on the player's current
location. Players can cancel movement by entering 0
in the destination menu.

## Game Objective

The player must locate an access keycard and a
replacement fuse, restore power to the facility,
and unlock the emergency exit.

The player loses if their health or flashlight
battery reaches zero.

## Requirements

- Python 3
- No external dependencies

The game utilizes Python's built-in random module
to generate environmental hazards.

## Running the Program

Open the project folder in Visual Studio Code and
run the following command in the terminal:

    python main.py

Alternatively, Windows users can execute:

    py main.py

## Known Limitations

- The game currently contains five locations.
- The game uses a command-line interface.
- Random encounters are currently limited to
  electrical hazards in the emergency corridor.
- Game progress is not saved between sessions.
- Most game logic is currently contained within main.py.
- Automated testing has not yet been incorporated.

## Planned Development

Throughout the remainder of the course, I plan to
expand and improve the application by implementing:

- Additional environmental events
- Improved inventory and equipment mechanics
- Functions and reusable modules
- Object-oriented programming
- Save and load functionality
- Exception handling
- Automated testing
- External library integration
- General improvements to gameplay and reliability

## Version History

### v0.2.0

- Expanded the initial prototype into a playable game.
- Implemented a game world using Python dictionaries.
- Added inventory management using Python lists.
- Implemented navigation and a continuous game loop.
- Added random hazards and resource consumption.
- Implemented functional win and lose conditions.

### v0.1.0

- Established the initial game concept.
- Implemented player information and statistics.
- Introduced the initial exploration decisions.
- Established the project repository.

## Development Environment

- Python
- Visual Studio Code
- Git
- GitHub

## Author

Isiah Torres

University of Advancing Technology
