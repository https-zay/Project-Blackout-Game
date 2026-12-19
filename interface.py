"""Project Blackout | MS539 - Programming Concepts

Module: interface.py
Version: 1.0.0
Purpose: Present live survival resources and mission information using Rich.
"""

from player import Player
from world import Location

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

def mission_objective(player: Player, power_restored: bool) -> str:
    """Return the next objective based on collected items and facility power."""
    if not power_restored:
        if player.has_item("Replacement Fuse"):
            return "Repair the generator."
        if player.has_item("Access Keycard"):
            return "Locate the replacement fuse."
        return "Locate the replacement fuse and access keycard."
    if not player.has_item("Access Keycard"):
        return "Recover the access keycard."
    return "Reach and unlock the emergency exit."


def dashboard_rows(player: Player, room: Location,
                   power_restored: bool) -> list[tuple[str, str, str]]:
    """Prepare the same label, value, and style data for both renderers."""
    description = room.description
    if room.name == "Generator Room" and power_restored:
        description = "The generator is running. The damaged steam pipe is still leaking."

    return [
        ("Survivor", player.name, ""),
        ("Location", room.name, ""),
        ("Situation", description, ""),
        ("Health", f"{resource_bar(player.health)} {player.health}/100",
         resource_style(player.health)),
        ("Flashlight", f"{resource_bar(player.battery_level)} {player.battery_level:.1f}%",
         resource_style(player.battery_level)),
        ("Power", "RESTORED" if power_restored else "OFFLINE",
         "green" if power_restored else "bold red"),
        ("Inventory", ", ".join(item.name for item in player.inventory) or "Empty", ""),
        ("Routes", ", ".join(room.exits), ""),
        ("Objective", mission_objective(player, power_restored), "bold cyan"),
    ]


def display_dashboard(player: Player, room: Location, power_restored: bool,
                      console=None) -> None:
    """Render the same game state with or without Rich."""
    rows = dashboard_rows(player, room, power_restored)
    title = "PROJECT BLACKOUT | FACILITY STATUS"

    if Console is None:
        print("\n" + title)
        print("-" * 60)
        for label, value, _ in rows:
            print(f"{label + ':':<12} {value}")
        return

    if console is None:
        console = Console()

    table = Table.grid(padding=(0, 2))
    table.add_column(style="bold")
    table.add_column()
    for label, value, style in rows:
        # Text objects prevent user-provided names from becoming Rich markup.
        table.add_row(label, Text(value, style=style))
    console.print(Panel(table, title=title, border_style="cyan", expand=False))
