"""Project Blackout | MS539 - Programming Concepts

Module: test_inventory.py
Version: 0.6.0
Purpose: Verify item acquisition, removal, effects and repeat-search behavior.
"""

from player import use_medkit, use_battery
from world import create_world, search_room, interact_with_systems


# =====================================================================
# Collection and consumption
# =====================================================================

def test_search_collects_items_and_consumes_battery():
    world = create_world()
    inventory = []
    charge = search_room("Maintenance Room", world, inventory, 75.0)
    assert inventory == ["Access Keycard", "Spare Battery"]
    assert world["Maintenance Room"]["items"] == []
    assert charge == 65.0


def test_repeat_search_does_not_duplicate_items():
    world = create_world()
    inventory = []
    charge = search_room("Maintenance Room", world, inventory, 75.0)
    charge = search_room("Maintenance Room", world, inventory, charge)
    assert inventory.count("Access Keycard") == 1
    assert inventory.count("Spare Battery") == 1
    assert charge == 65.0


def test_item_used_only_once():
    inventory = ["Medkit"]
    health = use_medkit(20, inventory)
    assert health == 50
    assert use_medkit(health, inventory) == 50
    assert inventory == []


def test_collected_battery_has_effect():
    world = create_world()
    inventory = []
    charge = search_room("Maintenance Room", world, inventory, 35.0)
    assert use_battery(charge, inventory) == 65.0
    assert inventory == ["Access Keycard"]


def test_repair_consumes_fuse_but_not_keycard():
    inventory = ["Replacement Fuse", "Access Keycard"]
    assert interact_with_systems("Generator Room", inventory, False, 50.0) == (True, False, 45.0)
    assert inventory == ["Access Keycard"]


def test_world_creation_has_independent_items():
    first = create_world()
    second = create_world()
    search_room("Maintenance Room", first, [], 75.0)
    assert second["Maintenance Room"]["items"] == ["Access Keycard", "Spare Battery"]
