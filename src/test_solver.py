from solver import *

solver = AgentSolver()

# Fact:
solver.add_fact("NB22")

# Rule:
# NB22 -> ~P21
# CNF: ~NB22 v ~P21

solver.add_rule(["~NB22", "~P21"])

print(solver.entails("~P21"))
