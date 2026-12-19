"""Project Blackout | MS539 - Programming Concepts

Module: hazard.py
Version: 0.7.0
Purpose: Represent environmental threats and their randomized effects.
"""

import random
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from player import Player


# =====================================================================
# Hazard Model
# =====================================================================

class Hazard:
    """Represent a threat that can damage the player when entering a room."""

    def __init__(self, name: str, description: str, damage: int,
                 safe_message: str) -> None:
        self.name = name
        self.description = description
        self.damage = damage
        self.safe_message = safe_message

    def apply_effect(self, player: "Player") -> bool:
        """Roll a one-in-three encounter chance and apply damage if triggered."""
        if random.randint(1, 3) == 1:
            player.take_damage(self.damage)
            print(f"{self.description} Health -{self.damage}.")
            return True

        print(self.safe_message)
        return False
