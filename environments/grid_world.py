"""A small deterministic grid world for learning reinforcement learning basics."""

from __future__ import annotations

from typing import Dict, Iterable, Optional, Tuple

Position = Tuple[int, int]

UP = 0
RIGHT = 1
DOWN = 2
LEFT = 3
ACTIONS = (UP, RIGHT, DOWN, LEFT)
ACTION_NAMES = {UP: "UP", RIGHT: "RIGHT", DOWN: "DOWN", LEFT: "LEFT"}
DELTAS = {UP: (-1, 0), RIGHT: (0, 1), DOWN: (1, 0), LEFT: (0, -1)}


class GridWorld:
    """GridWorld with a start, goal, walls, and a small step penalty.

    Coordinates are (row, column). step() returns
    (next_state, reward, terminated, info).
    """

    def __init__(
        self,
        rows: int = 6,
        cols: int = 6,
        start: Position = (0, 0),
        goal: Position = (5, 5),
        walls: Optional[Iterable[Position]] = None,
        max_steps: int = 100,
    ) -> None:
        if rows <= 0 or cols <= 0:
            raise ValueError("rows and cols must be positive")
        if max_steps <= 0:
            raise ValueError("max_steps must be positive")

        self.rows = rows
        self.cols = cols
        self.start = start
        self.goal = goal
        default_walls = [(1, 1), (1, 2), (3, 3), (4, 3), (2, 4)]
        self.walls = set(default_walls if walls is None else walls)
        self.max_steps = max_steps

        for name, position in (("start", start), ("goal", goal)):
            if not self._inside(position):
                raise ValueError(f"{name} must be inside the grid")
        if any(not self._inside(wall) for wall in self.walls):
            raise ValueError("all walls must be inside the grid")
        if start in self.walls or goal in self.walls:
            raise ValueError("start and goal cannot be walls")
        if start == goal:
            raise ValueError("start and goal must be different")

        self.state = self.start
        self.steps = 0
        self.done = False

    def _inside(self, position: Position) -> bool:
        row, col = position
        return 0 <= row < self.rows and 0 <= col < self.cols

    def reset(self) -> Position:
        """Reset the episode and return the initial state."""
        self.state = self.start
        self.steps = 0
        self.done = False
        return self.state

    def get_state(self) -> Position:
        return self.state

    def step(self, action: int):
        """Apply an action and return (state, reward, terminated, info)."""
        if self.done:
            raise RuntimeError("Episode is finished. Call reset() before step().")
        if action not in ACTIONS:
            raise ValueError(f"Invalid action: {action}")

        dr, dc = DELTAS[action]
        candidate = (self.state[0] + dr, self.state[1] + dc)
        hit_wall = not self._inside(candidate) or candidate in self.walls

        if hit_wall:
            reward = -0.05
        else:
            self.state = candidate
            reward = -0.01

        self.steps += 1
        terminated = self.state == self.goal
        truncated = self.steps >= self.max_steps and not terminated
        if terminated:
            reward = 1.0
        self.done = terminated or truncated

        info: Dict[str, object] = {
            "hit_wall": hit_wall,
            "steps": self.steps,
            "truncated": truncated,
        }
        return self.state, reward, terminated, info

    def render_ascii(self) -> str:
        """Return a compact text representation, useful for debugging."""
        lines = []
        for row in range(self.rows):
            cells = []
            for col in range(self.cols):
                position = (row, col)
                if position == self.state:
                    cell = "A"
                elif position == self.goal:
                    cell = "G"
                elif position == self.start:
                    cell = "S"
                elif position in self.walls:
                    cell = "#"
                else:
                    cell = "."
                cells.append(cell)
            lines.append(" ".join(cells))
        return "\n".join(lines)
