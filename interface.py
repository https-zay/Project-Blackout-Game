"""Project Blackout | MS539 - Programming Concepts

Module: interface.py
Version: 0.7.0
Purpose: Present live survival resources and mission information using Rich.
"""

from player import Player, display_status
from world import Location, display_location

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
except ImportError:
    Console = None


# =====================================================================
# Resource Visualization
# =====================================================================

def resource_style(value: float) -> str:
    """Return a warning color based on the remaining resource percentage."""
    if value <= 25:
        return "bold red"
    if value <= 50:
        return "yellow"
    return "green"


def resource_bar(value: float) -> str:
    """Represent a bounded percentage with a 20-character progress bar."""
    filled = int(max(0, min(100, value)) / 5)
    return "[" + "#" * filled + "-" * (20 - filled) + "]"


# =====================================================================
# Terminal Interface
# =====================================================================

def display_dashboard(player: Player, room: Location, power_restored: bool,
                      console=None) -> None:
    """Render current resources and mission status without modifying game state."""
    if Console is None:
        display_location(room, power_restored)
        display_status(player, power_restored)
        return

    if console is None:
        console = Console()

    table = Table.grid(padding=(0, 2))
    table.add_column(style="bold")
    table.add_column()
    table.add_row("Survivor", Text(player.name))
    table.add_row("Location", Text(room.name))
    if room.name == "Generator Room" and power_restored:
        description = "The generator is running. The damaged steam pipe is still leaking."
    else:
        description = room.description
    table.add_row("Situation", Text(description))
    table.add_row("Health", Text(
        f"{resource_bar(player.health)} {player.health}/100",
        style=resource_style(player.health)
    ))
    table.add_row("Flashlight", Text(
        f"{resource_bar(player.battery_level)} {player.battery_level:.1f}%",
        style=resource_style(player.battery_level)
    ))
    table.add_row("Power", Text(
        "RESTORED" if power_restored else "OFFLINE",
        style="green" if power_restored else "bold red"
    ))
    inventory = ", ".join(item.name for item in player.inventory) or "Empty"
    table.add_row("Inventory", Text(inventory))
    table.add_row("Routes", Text(", ".join(room.exits)))

    if not power_restored and not player.has_item("Replacement Fuse"):
        if player.has_item("Access Keycard"):
            objective = "Locate the replacement fuse."
        else:
            objective = "Locate the replacement fuse and access keycard."
    elif not power_restored:
        objective = "Repair the generator."
    elif not player.has_item("Access Keycard"):
        objective = "Recover the access keycard."
    else:
        objective = "Reach and unlock the emergency exit."
    table.add_row("Objective", Text(objective, style="bold cyan"))

    # Text objects keep player-provided names separate from Rich markup.
    console.print(Panel(table, title="PROJECT BLACKOUT | FACILITY STATUS",
                        border_style="cyan", expand=False))
