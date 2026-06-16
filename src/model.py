from __future__ import annotations

from dataclasses import dataclass

from solver import get_adjacent_cells


@dataclass
class Cell:
    x: int
    y: int
    has_pit: bool = False
    has_wumpus: bool = False
    has_gold: bool = False
    breeze: bool = False
    stench: bool = False
    is_safe: bool = False
    visited: bool = False


@dataclass
class Agent:
    x: int
    y: int
    has_gold: bool = False
    is_alive: bool = True


class World:
    def __init__(self, size: int = 4) -> None:
        self.size = size
        self.grid = [
            [Cell(x, y) for y in range(1, size + 1)]
            for x in range(1, size + 1)
        ]
        self.agent: Agent | None = None

    def get_cell(self, x: int, y: int) -> Cell:
        if not (1 <= x <= self.size and 1 <= y <= self.size):
            raise ValueError(f"Cell ({x}, {y}) is outside the {self.size}x{self.size} map")
        return self.grid[x - 1][y - 1]

    def set_agent(self, agent: Agent) -> None:
        self.agent = agent
        cell = self.get_cell(agent.x, agent.y)
        cell.is_safe = True
        cell.visited = True

    def add_pit(self, x: int, y: int) -> None:
        self.get_cell(x, y).has_pit = True

    def add_wumpus(self, x: int, y: int) -> None:
        self.get_cell(x, y).has_wumpus = True

    def add_gold(self, x: int, y: int) -> None:
        self.get_cell(x, y).has_gold = True

    def compute_percepts(self) -> None:
        for x in range(1, self.size + 1):
            for y in range(1, self.size + 1):
                cell = self.get_cell(x, y)
                cell.breeze = False
                cell.stench = False

        for x in range(1, self.size + 1):
            for y in range(1, self.size + 1):
                cell = self.get_cell(x, y)
                for nx, ny in get_adjacent_cells(x, y, self.size, self.size):
                    neighbor = self.get_cell(nx, ny)
                    if cell.has_pit:
                        neighbor.breeze = True
                    if cell.has_wumpus:
                        neighbor.stench = True


def init_wumpus_world(map_id: int = 0) -> World:
    if map_id != 0:
        raise ValueError("Only Map 0 is defined for this assignment")

    world = World(size=4)
    world.add_wumpus(1, 3)
    world.add_pit(2, 1)
    world.add_pit(3, 4)
    world.add_gold(1, 4)
    world.compute_percepts()
    world.set_agent(Agent(3, 2))
    return world
