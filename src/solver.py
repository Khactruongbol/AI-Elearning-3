from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Iterable


def literal(name: str, x: int, y: int) -> str:
    return f"{name}{x}{y}"


def negate(lit: str) -> str:
    return lit[1:] if lit.startswith("~") else "~" + lit


def get_adjacent_cells(x: int, y: int, width: int = 4, height: int = 4) -> list[tuple[int, int]]:
    adjacent: list[tuple[int, int]] = []
    if y < height:
        adjacent.append((x, y + 1))
    if y > 1:
        adjacent.append((x, y - 1))
    if x > 1:
        adjacent.append((x - 1, y))
    if x < width:
        adjacent.append((x + 1, y))
    return adjacent


@dataclass(frozen=True)
class Clause:
    """A CNF clause stored as an immutable set of literals."""

    literals: frozenset[str]

    def __init__(self, literals: Iterable[str]):
        object.__setattr__(self, "literals", frozenset(literals))

    def is_empty(self) -> bool:
        return not self.literals

    def is_tautology(self) -> bool:
        return any(negate(lit) in self.literals for lit in self.literals)

    def __repr__(self) -> str:
        return "[]" if self.is_empty() else " OR ".join(sorted(self.literals))


class KnowledgeBase:
    def __init__(self) -> None:
        self._clauses: list[Clause] = []

    def tell(self, clause: Clause) -> None:
        if not clause.is_tautology() and clause not in self._clauses:
            self._clauses.append(clause)

    def get_clauses(self) -> list[Clause]:
        return list(self._clauses)


class ResolutionEngine:
    @staticmethod
    def resolve(c1: Clause, c2: Clause) -> set[Clause]:
        resolvents: set[Clause] = set()
        for lit in c1.literals:
            opposite = negate(lit)
            if opposite not in c2.literals:
                continue
            merged = (c1.literals - {lit}) | (c2.literals - {opposite})
            clause = Clause(merged)
            if not clause.is_tautology():
                resolvents.add(clause)
        return resolvents

    @staticmethod
    def entails(kb: KnowledgeBase, alpha: str, trace: bool = False) -> bool:
        clauses: set[Clause] = set(kb.get_clauses())
        clauses.add(Clause({negate(alpha)}))

        if trace:
            print(f"\n===== TRACE: KB |= {alpha} =====")
            for i, clause in enumerate(sorted(clauses, key=repr), start=1):
                print(f"{i:02d}. {clause}")

        while True:
            new_clauses: set[Clause] = set()
            for c1, c2 in combinations(clauses, 2):
                for resolvent in ResolutionEngine.resolve(c1, c2):
                    if resolvent.is_empty():
                        if trace:
                            print(f"Resolve ({c1}) with ({c2}) -> []")
                            print(f"Conclusion: KB entails {alpha}")
                        return True
                    if resolvent not in clauses:
                        new_clauses.add(resolvent)
                        if trace:
                            print(f"Resolve ({c1}) with ({c2}) -> {resolvent}")

            if not new_clauses:
                if trace:
                    print(f"Conclusion: KB does not entail {alpha}")
                return False

            clauses |= new_clauses


class AgentSolver:
    def __init__(self, width: int = 4, height: int = 4, trace: bool = False) -> None:
        self.width = width
        self.height = height
        self.trace = trace
        self.kb = KnowledgeBase()

    def add_fact(self, fact: str) -> None:
        self.kb.tell(Clause({fact}))

    def add_rule(self, literals: Iterable[str]) -> None:
        self.kb.tell(Clause(literals))

    def entails(self, proposition: str) -> bool:
        return ResolutionEngine.entails(self.kb, proposition, trace=self.trace)

    def mark_safe(self, x: int, y: int) -> None:
        self.add_fact("~" + literal("P", x, y))
        self.add_fact("~" + literal("W", x, y))

    def observe(self, x: int, y: int, breeze: bool, stench: bool) -> None:
        self.mark_safe(x, y)
        self.add_fact(literal("B", x, y) if breeze else "~" + literal("B", x, y))
        self.add_fact(literal("S", x, y) if stench else "~" + literal("S", x, y))

        neighbors = get_adjacent_cells(x, y, self.width, self.height)
        if breeze:
            self.add_rule(literal("P", nx, ny) for nx, ny in neighbors)
        else:
            for nx, ny in neighbors:
                self.add_rule([literal("B", x, y), "~" + literal("P", nx, ny)])

        if stench:
            self.add_rule(literal("W", nx, ny) for nx, ny in neighbors)
        else:
            for nx, ny in neighbors:
                self.add_rule([literal("S", x, y), "~" + literal("W", nx, ny)])

    def is_safe(self, x: int, y: int) -> bool:
        return self.entails("~" + literal("P", x, y)) and self.entails(
            "~" + literal("W", x, y)
        )

    def is_safe_move(self, x: int, y: int) -> bool:
        return self.is_safe(x, y)

    def print_kb(self) -> None:
        print("\n===== KNOWLEDGE BASE =====")
        for clause in self.kb.get_clauses():
            print(clause)
        print("==========================")
