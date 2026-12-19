"""Project Blackout | MS539 - Programming Concepts

Module: test_player.py
Version: 0.6.0
Purpose: Verify player input and normal, boundary and invalid resource behavior.
"""

import pytest

from player import get_player_name, use_medkit, use_battery


# =====================================================================
# Health and input behavior
# =====================================================================

@pytest.mark.parametrize("starting, expected", [(60, 90), (70, 100), (90, 100)])
def test_medkit_restores_health(starting, expected):
    inventory = ["Medkit"]
    assert use_medkit(starting, inventory) == expected
    assert inventory == []


def test_full_health_does_not_consume_medkit():
    inventory = ["Medkit"]
    assert use_medkit(100, inventory) == 100
    assert inventory == ["Medkit"]


def test_missing_medkit_preserves_health():
    assert use_medkit(45, []) == 45


@pytest.mark.parametrize("starting, expected", [(30.0, 70.0), (60.0, 100.0), (90.0, 100.0)])
def test_battery_replacement(starting, expected):
    inventory = ["Spare Battery"]
    assert use_battery(starting, inventory) == expected
    assert inventory == []


def test_full_battery_preserves_spare():
    inventory = ["Spare Battery"]
    assert use_battery(100.0, inventory) == 100.0
    assert inventory == ["Spare Battery"]


def test_missing_battery_preserves_charge():
    assert use_battery(25.0, []) == 25.0


def test_blank_name_retries(monkeypatch):
    responses = iter(["   ", "Isiah"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(responses))
    assert get_player_name() == "Isiah"
