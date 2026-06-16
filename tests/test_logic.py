import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from main import build_report_solver
from model import init_wumpus_world
from solver import AgentSolver, get_adjacent_cells


class WumpusLogicTest(unittest.TestCase):
    def test_adjacent_cells_for_report_position(self):
        self.assertEqual(
            get_adjacent_cells(3, 2),
            [(3, 3), (3, 1), (2, 2), (4, 2)],
        )

    def test_resolution_entails_simple_cnf_rule(self):
        solver = AgentSolver()
        solver.add_fact("~B22")
        solver.add_rule(["B22", "~P21"])
        self.assertTrue(solver.entails("~P21"))

    def test_no_breeze_and_no_stench_make_neighbors_safe(self):
        solver = AgentSolver()
        solver.observe(2, 2, breeze=False, stench=False)

        for x, y in get_adjacent_cells(2, 2):
            self.assertTrue(solver.is_safe(x, y))

    def test_report_scenario_proves_cell_42_safe(self):
        solver = build_report_solver()
        self.assertTrue(solver.entails("~P42"))
        self.assertTrue(solver.entails("~W42"))
        self.assertTrue(solver.is_safe_move(4, 2))

    def test_map_zero_initialization(self):
        world = init_wumpus_world(map_id=0)
        self.assertTrue(world.get_cell(1, 3).has_wumpus)
        self.assertTrue(world.get_cell(2, 1).has_pit)
        self.assertTrue(world.get_cell(3, 4).has_pit)
        self.assertTrue(world.get_cell(1, 4).has_gold)
        self.assertEqual((world.agent.x, world.agent.y), (3, 2))


if __name__ == "__main__":
    unittest.main()
