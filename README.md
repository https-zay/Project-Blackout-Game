# Project Blackout

A Python adventure and survival game developed for MS539 - Programming Concepts at the University of Advancing Technology.

## Project Description

Project Blackout takes place in an underground research facility following a catastrophic infrastructure failure. The player, a cybersecurity specialist, must explore the facility, manage resources, restore critical systems and escape.

## Development Track

Core Developer Track

## Current Version

v0.3.0 - Functions and Modular Architecture

## Current Features

- Five interconnected locations and a continuous game loop
- Exploration, movement, health and flashlight battery management
- Inventory, collectible items, medkits and batteries
- Random electrical hazards, generator repair and access control
- Functional win and lose conditions
- Input validation, reusable functions, module imports, type hints and docstrings

## Project Structure

| File | Purpose |
|---|---|
| main.py | Application entry point, menus, game loop and ending |
| world.py | Facility layout, navigation, exploration, hazards and system interactions |
| player.py | Player input, status, healing and battery replacement |
| README.md | Project documentation |
| .gitignore | Excludes local and generated files |

## Game Controls

| Input | Action |
|---|---|
| 1 | Move to another room |
| 2 | Search the current room |
| 3 | Use a medkit |
| 4 | Use a spare battery |
| 5 | Interact with facility systems |
| 0 | Quit |

Enter 0 in the destination menu to cancel movement. Invalid selections prompt the player to try again.

## Game Objective

Find the access keycard and replacement fuse, restore power, and unlock the emergency exit. Health or battery depletion ends the game.

## Requirements and Running the Program

Python 3.9 or newer; no external game dependencies. In the VS Code terminal:

    python main.py

## Known Limitations

- Five locations with a command-line interface.
- Electrical hazards are limited to the emergency corridor.
- Progress is not saved between sessions.
- Player and world state use functions and collections.
- Automated testing has not yet been incorporated.

## Planned Development

- Object-oriented programming and improved inventory architecture.
- Additional environmental events.
- Save/load functionality, exception handling and automated testing.
- External library integration and general reliability improvements.

## Version History

- v0.3.0: Refactored game into three Python modules; improved input validation, scope and documentation.
- v0.2.0: Implemented exploration, inventory, random hazards, resource management and win/lose conditions.
- v0.1.0: Established the initial game concept, player information and exploration decisions.

## Assignment 3.1 Debugging Report

### Problem Identified

Invalid movement input in the previous version returned the player to the main menu instead of prompting for a valid destination.

### Debugging Process

A breakpoint was placed within the main gameplay loop in main.py. After selecting movement (option 1), execution was stepped into the movement function and through the invalid-selection handling to inspect the new loop.

### Resolution

The movement validation logic was reorganized into a while loop that continues to prompt until the player provides a valid destination or cancels.

### Verification

The new validation loop was stepped through to verify that invalid input was handled without returning the player to the main menu.

## Development Environment

Python, Visual Studio Code, Git and GitHub.

## Author

Isiah Torres - University of Advancing Technology
