from model import init_wumpus_world
from solver import AgentSolver, get_adjacent_cells


def build_report_solver(trace: bool = False) -> AgentSolver:
    solver = AgentSolver(trace=trace)
    solver.observe(3, 2, breeze=True, stench=True)

    # Information gathered from later observations in the report.
    solver.add_fact("~P42")
    solver.add_fact("~W42")
    return solver


def main() -> None:
    world = init_wumpus_world(map_id=0)
    solver = build_report_solver(trace=False)
    agent = world.agent
    if agent is None:
        raise RuntimeError("World has no agent")

    current = (3, 2)
    next_cell = (4, 2)
    print("=== Wumpus World Knowledge-Based Agent ===")
    print(f"Map size: {world.size}x{world.size}")
    print(f"Agent starts at: {current}")
    print(f"Adjacent cells: {get_adjacent_cells(*current)}")
    print("Observed at (3,2): Breeze=True, Stench=True")
    print("Additional safe evidence: ~P42 and ~W42")
    print()
    print(f"KB entails ~P42: {solver.entails('~P42')}")
    print(f"KB entails ~W42: {solver.entails('~W42')}")
    print(f"Safe{next_cell}: {solver.is_safe_move(*next_cell)}")

    if solver.is_safe_move(*next_cell):
        agent.x, agent.y = next_cell
        print(f"Decision: move Agent to {next_cell}")
    else:
        print("Decision: do not move; no safe proof is available")


if __name__ == "__main__":
    main()
