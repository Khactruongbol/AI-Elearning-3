class Clause:
    """
    Đại diện một mệnh đề CNF.
    Ví dụ:
        {"~B22", "~P21"}
    tương đương:
        ¬B22 V ¬P21
    """

    def __init__(self, literals):
        self.literals = frozenset(literals)

    def __repr__(self):
        return " OR ".join(sorted(self.literals))


class KnowledgeBase:
    """
    Cơ sở tri thức (KB).
    Lưu toàn bộ các mệnh đề logic.
    """

    def __init__(self):
        self.clauses = []

    def tell(self, clause):
        self.clauses.append(clause)

    def get_clauses(self):
        return self.clauses


class ResolutionEngine:
    @staticmethod
    def negate(literal):

        if literal.startswith("~"):
            return literal[1:]
        return "~" + literal

    @staticmethod
    def resolve(c1, c2):
        resolvents = []
        for literal in c1.literals:
            neg_literal = ResolutionEngine.negate(literal)
            if neg_literal in c2.literals:
                new_clause = (c1.literals - {literal}).union(
                    c2.literals - {neg_literal}
                )

                resolvents.append(Clause(new_clause))
        return resolvents

    @staticmethod
    def entails(kb, alpha):
        """
        Kiểm tra:
            KB |= alpha
        bằng Resolution Refutation
        """

        clauses = list(kb.get_clauses())

        clauses.append(Clause({ResolutionEngine.negate(alpha)}))

        new = set()

        while True:
            pairs = []
            for i in range(len(clauses)):
                for j in range(i + 1, len(clauses)):
                    pairs.append((clauses[i], clauses[j]))

            for c1, c2 in pairs:
                resolvents = ResolutionEngine.resolve(c1, c2)

                for r in resolvents:
                    if len(r.literals) == 0:
                        return True
                    new.add(r.literals)

            existing = {c.literals for c in clauses}

            if new.issubset(existing):
                return False

            for lits in new:

                clauses.append(Clause(set(lits)))


class AgentSolver:
    def __init__(self):

        self.kb = KnowledgeBase()

    def add_fact(self, fact):
        """
        Ví dụ:
            add_fact("NB22")
        """

        self.kb.tell(Clause({fact}))

    def add_rule(self, literals):
        """
        Ví dụ:
            ["~NB22", "~P21"]
        """

        self.kb.tell(Clause(set(literals)))

    def entails(self, proposition):

        return ResolutionEngine.entails(self.kb, proposition)

    def is_safe(self, x, y):

        pit = f"P{x}{y}"
        wumpus = f"W{x}{y}"

        no_pit = self.entails("~" + pit)

        no_wumpus = self.entails("~" + wumpus)

        return no_pit and no_wumpus

    def print_kb(self):

        print("\n===== KNOWLEDGE BASE =====")

        for clause in self.kb.get_clauses():
            print(clause)

        print("==========================")
