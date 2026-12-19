# Project Blackout

**MS539 - Programming Concepts | Core Developer Track | v1.0.0**

A Python-based adventure and survival game developed for the University of Advancing Technology.

## Project Overview

Project Blackout takes place within an underground research facility that has experienced a catastrophic failure of its critical infrastructure. The player assumes the role of a cybersecurity specialist who must explore the facility, manage resources, restore critical systems, and ultimately find a way to escape.

## Development Track

Core Developer Track

## Current Version

v1.0.0 - Final Release

## Features

- Five interconnected locations with descriptions, exits, items, and hazards.
- Continuous gameplay loop with interactive navigation.
- Player health, flashlight battery, and inventory management.
- Collectible item objects: medkits, spare batteries, an access keycard, and a replacement fuse.
- Two environmental hazard objects: an electrical arc and a steam leak.
- Random encounters, generator repair, and emergency exit access.
- Functional win, lose, and quit conditions.
- Input validation that allows the player to retry invalid selections.
- Modular architecture with classes, functions, type hints, and docstrings.
- JSON save/load functionality with validation and recovery from missing or malformed files.
- Rich terminal dashboard showing live health, battery, power, inventory, routes, and the current objective.
- Automated pytest coverage of gameplay, persistence, input errors, and the dashboard.

## Project Structure

```text
project-blackout/
├── main.py
├── player.py
├── item.py
├── hazard.py
├── world.py
├── persistence.py
├── interface.py
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
├── tests/
│   ├── test_player.py
│   ├── test_inventory.py
│   ├── test_world.py
│   ├── test_persistence.py
│   ├── test_regression.py
│   └── test_interface.py
├── README.md
└── .gitignore
```

| File | Responsibility |
| --- | --- |
| `main.py` | Entry point, menus, and gameplay coordination. |
| `player.py` | Player state, resources, inventory, and name validation. |
| `item.py` | Collectible objects, consumable effects, and item factories. |
| `hazard.py` | Environmental threats and randomized effects. |
| `world.py` | Location objects, movement, exploration, and facility interactions. |
| `persistence.py` | JSON serialization, save validation, and object restoration. |
| `interface.py` | Shared mission status data, Rich rendering, and plain-text fallback. |
| `requirements.txt` | Runtime dependency. |
| `requirements-dev.txt` | Runtime and automated testing dependencies. |
| `tests/` | Automated unit, integration, and regression tests. |
| `pytest.ini` | Test discovery configuration. |
| `.gitignore` | Excludes local environments, caches, editor files, and save data. |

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
| 6 | Save progress. |
| 7 | Load the most recent save. |
| 0 | Quit the game. |

Movement options depend on the current location. Entering 0 in the destination menu cancels movement. Invalid selections prompt the player to try again without consuming resources.

## Game Objective

Find an access keycard and a replacement fuse, restore power to the facility, and unlock the emergency exit. The player loses if health or flashlight battery reaches zero.

The player begins with 100 health, 75% battery, and two medkits. Movement costs five battery percentage points, successful searches cost ten, and generator repair costs five. Medkits restore up to 30 health points; spare batteries restore up to 40 battery percentage points. Each hazardous room entry has a one-in-three chance of injury: electrical arcs cause 15 damage and steam leaks cause 10 damage.

## Installation

- Python 3.9 or newer.
- Rich 13.9.4 for the enhanced terminal interface.
- pytest for development and automated testing.

Open the project folder in Visual Studio Code. In the PowerShell terminal:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Running the Game

```powershell
.\.venv\Scripts\python.exe main.py
```

Using the virtual environment's Python directly avoids PowerShell activation-policy issues. Alternatively, select the `.venv` interpreter in VS Code and activate it before running `python main.py`.

On macOS or Linux, use `.venv/bin/python` in place of `.\.venv\Scripts\python.exe`.

## External Integration

Rich is a third-party terminal formatting library. It was selected because health and flashlight battery directly determine survival in Project Blackout. The dashboard presents those resources as 20-character progress bars with the exact values, making it easier for the player to determine when to use a medkit or spare battery.

The dashboard also presents the current location, description, facility power, inventory, available routes and objective. It updates after gameplay actions, including movement, resource usage, generator repair, and loading a save.

The resource colors are green above 50%, yellow from above 25% through 50%, and red at 25% or below. The numeric values and bar lengths still communicate resource levels if the terminal cannot display colors. Rich formatting is isolated in `interface.py`; the existing Player and Location objects remain responsible for gameplay logic.

Install the pinned version using `python -m pip install -r requirements.txt` with the project's virtual environment active. No API keys, accounts, network calls at runtime, or additional configuration are required. If Rich is unavailable, the game renders the same dashboard data in plain text. Both displays include resource bars, inventory, routes, and the current objective.

## Saving and Loading Progress

Select option 6 to write the current state to `savegame.json` in the project directory. Select option 7 to restore the last saved game. The file stores player resources, inventory, power status, remaining items, and visited locations. Only known item names are converted into Item objects. A missing, unreadable, or invalid save produces an error message without replacing the active game. Saving writes to a uniquely named temporary file in the same directory, then replaces the previous save only after writing succeeds. A failed replacement preserves the prior save; the temporary file is cleaned up when possible.

The JSON file is excluded from Git because it contains local player-specific progress. Older v0.6.0 saves without visited-location information can also be loaded; only the starting and current rooms are marked visited for those files.

## Testing

Install the development requirements and run pytest:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -v
```

The Assignment 6 function-based tests have been adapted to the object-oriented game model rather than removed from the project's development history. The new suite covers resource boundaries, item collection and consumption, navigation, both environmental hazards, win/lose conditions, JSON validation, interrupted terminal input, and Rich dashboard rendering and fallback. The final release adds tests for objective transitions, identical essential information in the two renderers, failure during save-file replacement, restoration across separate sessions, and continued gameplay after a corrupt save. The suite contains 77 tests.

## Known Limitations

- The facility contains five rooms and uses a command-line interface.
- Random encounters are limited to two environmental hazards.
- Saving supports one local save file. There is no explicit save schema version or migration system beyond basic compatibility with v0.6.0 saves. Validation rejects malformed fields but does not prevent every possible manually edited game-state inconsistency.
- This Core Developer project does not require a graphical interface or external API.

## Planned Development

Future versions could support additional facility locations, multiple save slots with explicit schema versions, and a more complete separation of game events from terminal output. These enhancements were intentionally deferred to keep the final Core Developer release focused and maintainable.

## Version History

### v1.0.0 - Final Release

- Consolidated the Rich and plain-text displays around one set of dashboard rows and a reusable mission objective function.
- Removed obsolete status-rendering functions from the Player and world modules.
- Improved temporary save file handling and preserved valid saves during failed replacements.
- Expanded regression and integration coverage to 77 tests.
- Completed installation instructions, final feature documentation, and known limitations.

### v0.7.0 - External Integration and Consolidated Game Systems

- Integrated Rich for resource visualization and a live facility status dashboard.
- Consolidated the object-oriented model from v0.4.0 and JSON persistence and input exception handling from v0.6.0.
- Adapted automated tests to the object-oriented model and added dashboard tests.
- Documented runtime dependencies, virtual environment setup, and the external integration.

### v0.6.0 - Function-Based Testing

- Added automated pytest coverage to the function-based v0.3.0 project as required by Assignment 6.
- Implemented JSON save/load and validated restoration of collected items.
- Fixed an EOFError regression by handling terminal interruptions.
- Maintained this procedural version separately from the object-oriented project.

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

The release was validated with Python 3.12.16, Rich 13.9.4, and pytest 9.2.0 in an isolated Linux environment. Windows PowerShell installation and execution instructions are provided above; run the suite on the local machine before submission.

## Author

Isiah Torres

University of Advancing Technology
