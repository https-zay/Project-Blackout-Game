"""Project Blackout | MS539 - Programming Concepts

Module: test_inventory.py
Version: 1.0.0
Purpose: Verify collection, consumption, resource costs and independent objects.
"""

from item import create_fuse, create_keycard, create_medkit
from player import Player
from world import create_world, interact_with_systems


# =====================================================================
# Item collection and consumption
# =====================================================================

def test_search_collects_items_and_consumes_battery():
    player = Player("Isiah")
    player.inventory.clear()
    room = create_world()["Maintenance Room"]
    room.search(player)
    assert [item.name for item in player.inventory] == ["Access Keycard", "Spare Battery"]
    assert room.items == []
    assert player.battery_level == 65.0


def test_repeat_search_does_not_duplicate_items():
    player = Player("Isiah")
    room = create_world()["Maintenance Room"]
    room.search(player)
    room.search(player)
    names = [item.name for item in player.inventory]
    assert names.count("Access Keycard") == 1
    assert names.count("Spare Battery") == 1
    assert player.battery_level == 65.0


def test_item_used_only_once():
    player = Player("Isiah")
    player.health = 20
    player.inventory = [create_medkit()]
    player.use_item("Medkit")
    player.use_item("Medkit")
    assert player.health == 50
    assert not player.inventory


def test_collected_battery_has_effect():
    player = Player("Isiah")
    player.inventory.clear()
    player.battery_level = 35.0
    create_world()["Maintenance Room"].search(player)
    player.use_item("Spare Battery")
    assert player.battery_level == 65.0
    assert player.has_item("Access Keycard")
    assert not player.has_item("Spare Battery")


def test_repair_consumes_fuse_but_not_keycard():
    player = Player("Isiah")
    player.current_location = "Generator Room"
    player.battery_level = 50.0
    player.inventory = [create_fuse(), create_keycard()]
    assert interact_with_systems(player, False) == (True, False)
    assert player.battery_level == 45.0
    assert [item.name for item in player.inventory] == ["Access Keycard"]


def test_world_creation_has_independent_items():
    first = create_world()
    second = create_world()
    first["Maintenance Room"].search(Player("Isiah"))
    assert [item.name for item in second["Maintenance Room"].items] == [
        "Access Keycard", "Spare Battery"
    ]
