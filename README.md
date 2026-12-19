# Project Blackout

A Python adventure and survival game developed for MS539 - Programming Concepts at the University of Advancing Technology.

## Project Description

Project Blackout takes place in an underground research facility following a catastrophic infrastructure failure. The player, a cybersecurity specialist, must explore the facility, manage resources, restore critical systems and escape.

## Development Track

Core Developer Track

## Current Version

v0.6.0 - Automated Testing (function-based track)

## Current Features

- Five interconnected locations and a continuous game loop
- Exploration, movement, health and flashlight battery management
- Inventory, collectible items, medkits and batteries
- Random electrical hazards, generator repair and access control
- Functional win and lose conditions
- Input validation, reusable functions, module imports, type hints and docstrings
- JSON save/load, including preservation of collected items and rejection of invalid save files
- Organized pytest suite covering normal, boundary, failure and regression cases
- Clean exit when terminal input closes or is interrupted

## Project Structure

| File | Purpose |
|---|---|
| main.py | Application entry point, menus, game loop and ending |
| world.py | Facility layout, navigation, exploration, hazards and system interactions |
| player.py | Player input, status, healing and battery replacement |
| persistence.py | Validate, save and restore JSON game state |
| tests/ | Automated player, inventory, world, persistence and regression tests |
| pytest.ini | Test discovery and import configuration |
| requirements-dev.txt | pytest development dependency |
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
| 6 | Save progress |
| 7 | Load progress |
| 0 | Quit |

Enter 0 in the destination menu to cancel movement. Invalid selections prompt the player to try again. The game writes one local save file (savegame.json); selecting Load restores player, inventory, location, power and uncollected items. Loading an invalid or missing save leaves the current session unchanged.

## Game Objective

Find the access keycard and replacement fuse, restore power, and unlock the emergency exit. Health or battery depletion ends the game.

## Requirements and Running the Program

Python 3.9 or newer; no external game dependencies. In the VS Code terminal:

    python main.py

## Known Limitations

- Five locations with a command-line interface.
- Electrical hazards are limited to the emergency corridor.
- One save slot; no automatic saving. Saves are intended for normal, active gameplay.
- Assignment 6.1 explicitly tests the function-based implementation rather than the separate OOP release.
- Tests do not exhaust every possible choice sequence or verify every terminal configuration.
- Save validation checks required fields and ranges but does not prove every possible inventory history is reachable.

## Planned Development

- External library integration in the next milestone.
- Continue improving the separate OOP release when course requirements call for it.
- Additional gameplay and reliability improvements, with tests retained to catch regressions.

## Testing

Install the development dependency and run the complete test suite from the repository root:

    python -m pip install -r requirements-dev.txt
    python -m pytest -v

Run individual files, for example:

    python -m pytest tests/test_player.py -v

| Test module | Coverage |
|---|---|
| test_player.py | Name validation, health recovery, battery recovery, maximum limits, missing items |
| test_inventory.py | Collection, repeat-search prevention, item effects and consumption |
| test_world.py | Connected rooms, movement, invalid choices, cancellation, deterministic hazards, mission gates and game endings |
| test_persistence.py | Save/load round trip, missing and malformed saves, invalid states and game-loop integration |
| test_regression.py | Clean exit on closed input stream |

Parameterized tests exercise several inputs to the same game rule. Mocked player input and random rolls make tests reproducible. Persistence tests use pytest's temporary directory fixture to avoid overwriting an actual game save.

### Assignment 6.1 Debugging and regression

- **Expected behavior:** Closing terminal input during gameplay should end the application cleanly.
- **Observed behavior:** The function-based baseline raised an unhandled EOFError in display_menu when input was closed.
- **Investigation:** The regression test simulated a valid player name followed by an EOFError at the next prompt. The pytest traceback identified the unhandled input call in main.py.
- **Cause:** The original application had no top-level handler for a closed input stream.
- **Correction:** The existing game loop was moved into run_game and main now catches EOFError and KeyboardInterrupt, reporting a controlled exit.
- **Verification:** The regression test failed against the reconstructed v0.3.0 baseline and passed with the correction. The complete reference suite passed 46 cases in the development test environment. Local verification and the video demonstration should be completed before submission.

Testing intentionally uses the procedural v0.3.0 game as the baseline. Minimal JSON persistence was added because the Assignment 6.1 rubric still requires persistence testing despite the removed Assignment 5.

## Version History

- v0.6.0: Added automated testing, minimal persistence, and input-closure regression fix to the function-based branch.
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
