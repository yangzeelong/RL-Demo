"""A baseline agent that chooses actions uniformly at random."""

import random

from environments.grid_world import ACTIONS


class RandomAgent:
    def __init__(self, seed=None):
        self._random = random.Random(seed)

    def select_action(self, state=None) -> int:
        """Choose one of the available actions. State is unused by this agent."""
        return self._random.choice(ACTIONS)
