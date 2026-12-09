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

v0.3.0 - Functions and Modular Architecture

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
- Improved input validation
- Reusable functions
- Modular program architecture
- Function type hints and docstrings
- Formatted command-line interface

## Project Structure

    project-blackout/
    ├── main.py
    ├── world.py
    ├── player.py
    ├── README.md
    └── .gitignore

### main.py

Serves as the application entry point and coordinates
the main gameplay loop, player actions, menus,
initialization, and game ending.

### world.py

Contains the facility locations, room descriptions,
navigation, exploration, random environmental events,
and facility system interactions.

### player.py

Contains functions responsible for player information,
status displays, medical kit usage, and battery
replacement.

### README.md

Contains project documentation, controls, running
instructions, current features, and development plans.

## Game Controls

| Input | Action |
|-------|--------|
| 1 | Move to another room |
| 2 | Search the current room |
| 3 | Use a medkit |
| 4 | Use a spare battery |
| 5 | Interact with facility systems |
| 0 | Quit the game |

Movement options depend on the player's current
location. Entering 0 in the destination menu cancels
movement.

Invalid selections prompt the player to try again.

## Game Objective

The player must locate an access keycard and a
replacement fuse, restore power to the facility,
and unlock the emergency exit.

The player loses if their health or flashlight
battery reaches zero.

## Requirements

- Python 3.9 or newer
- No external dependencies

The game utilizes Python's built-in random module.

## Running the Program

Open the project folder in Visual Studio Code and
run the following command in the terminal:

    python main.py

Alternatively, Windows users can execute:

    py main.py

## Known Limitations

- The game currently contains five locations.
- The game uses a command-line interface.
- Random encounters are limited to electrical hazards.
- Game progress is not saved between sessions.
- Player state is managed using variables and lists.
- Object-oriented programming has not yet been added.
- Automated testing has not yet been incorporated.

## Planned Development

Throughout the remainder of the course, I plan to
continue improving the application by implementing:

- Object-oriented programming
- Improved player and inventory architecture
- Additional environmental events
- Save and load functionality
- Exception handling
- Automated testing
- External library integration
- General gameplay and reliability improvements

## Version History

### v0.3.0

- Refactored the existing game into three Python files.
- Implemented reusable functions and module imports.
- Improved variable scope.
- Added function type hints and docstrings.
- Improved action and movement input validation.
- Preserved the gameplay mechanics from version 0.2.0.

### v0.2.0

- Implemented five interconnected locations.
- Introduced inventory management and navigation.
- Added a continuous game loop.
- Implemented random hazards and resource management.
- Added functional win and lose conditions.

### v0.1.0

- Established the initial game concept.
- Implemented player information and statistics.
- Introduced initial exploration decisions.
- Established the project repository.

## Development Environment

- Python
- Visual Studio Code
- Git
- GitHub

## Author

Isiah Torres

University of Advancing Technology
