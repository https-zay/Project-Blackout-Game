"""Project Blackout | MS539 - Programming Concepts

Module: test_interface.py
Version: 1.0.0
Purpose: Verify the external Rich integration and its graceful fallback.
"""

from io import StringIO

import pytest
from rich.console import Console

import interface
from item import create_fuse, create_keycard
from player import Player
from world import create_world


# =====================================================================
# Resource display and presentation boundaries
# =====================================================================

@pytest.mark.parametrize("value, expected", [
    (0, "[--------------------]"), (50, "[##########----------]"),
    (100, "[####################]"), (-5, "[--------------------]"),
    (110, "[####################]"),
])
def test_resource_bar(value, expected):
    assert interface.resource_bar(value) == expected


@pytest.mark.parametrize("value, expected", [
    (0, "bold red"), (25, "bold red"), (26, "yellow"),
    (50, "yellow"), (51, "green"), (100, "green"),
])
def test_warning_thresholds(value, expected):
    assert interface.resource_style(value) == expected


def test_live_dashboard_renders_current_state_without_mutation():
    player = Player("[red]Isiah[/red]")
    player.health = 30
    player.battery_level = 25.0
    player.add_item(create_fuse())
    room = create_world()["Control Room"]
    stream = StringIO()
    console = Console(file=stream, width=108, force_terminal=False)
    interface.display_dashboard(player, room, False, console)
    output = stream.getvalue()
    for expected in ("FACILITY STATUS", "30/100", "25.0%", "OFFLINE",
                     "Replacement Fuse", "Repair the generator", "[red]Isiah[/red]",
                     "Control Room", "Maintenance Room"):
        assert expected in output
    assert player.health == 30
    assert player.battery_level == 25.0
    assert player.has_item("Replacement Fuse")


def test_dashboard_reflects_restored_power_and_updated_objective():
    player = Player("Isiah")
    player.add_item(create_keycard())
    room = create_world()["Generator Room"]
    stream = StringIO()
    interface.display_dashboard(
        player, room, True, Console(file=stream, width=108, force_terminal=False)
    )
    output = stream.getvalue()
    assert "RESTORED" in output
    assert "Reach and unlock the emergency exit" in output
    assert "generator is running" in output


def test_missing_rich_falls_back_to_plain_text(monkeypatch, capsys):
    monkeypatch.setattr(interface, "Console", None)
    player = Player("Isiah")
    interface.display_dashboard(player, create_world()["Control Room"], False)
    output = capsys.readouterr().out
    assert "Control Room" in output
    assert "Locate the replacement fuse and access keycard." in output
    assert "Routes:" in output
    assert "OFFLINE" in output
    assert "Health:" in output
    assert "75.0%" in output


def test_dashboard_updates_objective_after_collecting_keycard():
    player = Player("Isiah")
    player.add_item(create_keycard())
    stream = StringIO()
    interface.display_dashboard(player, create_world()["Maintenance Room"], False,
                                Console(file=stream, width=108, force_terminal=False))
    assert "Locate the replacement fuse." in stream.getvalue()


@pytest.mark.parametrize("has_fuse, has_keycard, powered, expected", [
    (False, False, False, "Locate the replacement fuse and access keycard."),
    (False, True, False, "Locate the replacement fuse."),
    (True, False, False, "Repair the generator."),
    (False, False, True, "Recover the access keycard."),
    (False, True, True, "Reach and unlock the emergency exit."),
])
def test_mission_objective_transitions(has_fuse, has_keycard, powered, expected):
    player = Player("Isiah")
    if has_fuse:
        player.add_item(create_fuse())
    if has_keycard:
        player.add_item(create_keycard())
    assert interface.mission_objective(player, powered) == expected


def test_both_renderers_use_restored_generator_description(monkeypatch, capsys):
    player = Player("Isiah")
    player.add_item(create_keycard())
    room = create_world()["Generator Room"]
    stream = StringIO()
    interface.display_dashboard(
        player, room, True, Console(file=stream, width=108, force_terminal=False)
    )
    monkeypatch.setattr(interface, "Console", None)
    interface.display_dashboard(player, room, True)
    plain = capsys.readouterr().out
    for message in ("The generator is running.", "RESTORED",
                    "Reach and unlock the emergency exit."):
        assert message in stream.getvalue()
        assert message in plain
