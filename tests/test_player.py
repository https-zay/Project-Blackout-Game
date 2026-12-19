"""Project Blackout | MS539 - Programming Concepts

Module: test_player.py
Version: 0.7.0
Purpose: Verify player resource boundaries, item usage, and name validation.
"""

import pytest

from item import create_medkit, create_spare_battery
from player import Player, get_player_name


# =====================================================================
# Resource boundaries and consumables
# =====================================================================

@pytest.mark.parametrize("starting, expected", [(60, 90), (70, 100), (90, 100)])
def test_medkit_restores_health(starting, expected):
    player = Player("Isiah")
    player.health = starting
    player.inventory = [create_medkit()]
    player.use_item("Medkit")
    assert player.health == expected
    assert not player.inventory


def test_full_health_preserves_medkit():
    player = Player("Isiah")
    player.use_item("Medkit")
    assert player.health == 100
    assert len(player.inventory) == 2


def test_missing_medkit_preserves_health():
    player = Player("Isiah")
    player.health = 45
    player.inventory.clear()
    player.use_item("Medkit")
    assert player.health == 45


@pytest.mark.parametrize("starting, expected", [
    (30.0, 70.0), (60.0, 100.0), (90.0, 100.0)
])
def test_battery_replacement(starting, expected):
    player = Player("Isiah")
    player.battery_level = starting
    player.inventory = [create_spare_battery()]
    player.use_item("Spare Battery")
    assert player.battery_level == expected
    assert not player.inventory


def test_full_battery_preserves_spare():
    player = Player("Isiah")
    player.battery_level = 100.0
    player.add_item(create_spare_battery())
    player.use_item("Spare Battery")
    assert player.battery_level == 100.0
    assert player.has_item("Spare Battery")


def test_missing_battery_preserves_charge():
    player = Player("Isiah")
    player.battery_level = 25.0
    player.use_item("Spare Battery")
    assert player.battery_level == 25.0


def test_blank_name_retries(monkeypatch):
    responses = iter(["   ", "Isiah"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    assert get_player_name() == "Isiah"
