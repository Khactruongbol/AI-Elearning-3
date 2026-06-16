# AI-Elearning-3

Source code tong hop cho bai EL03: The Wumpus World Knowledge-Based Agent.

## Cau truc

- `src/model.py`: dinh nghia `Cell`, `Agent`, `World` va khoi tao Map 0.
- `src/solver.py`: Knowledge Base, Clause CNF, Resolution Engine va `AgentSolver`.
- `src/main.py`: chuong trinh chay kich ban suy luan tu o `(3,2)` den o `(4,2)`.
- `tests/test_logic.py`: bo test kiem tra adjacency, resolution, percept rules va Map 0.

## Cach chay

```bash
python src/main.py
```

Ket qua mong doi:

```text
KB entails ~P42: True
KB entails ~W42: True
Safe(4, 2): True
Decision: move Agent to (4, 2)
```

## Chay test

```bash
python -m unittest discover -s tests -v
```

## Y tuong suy luan

Agent khong biet truoc toan bo ban do. Agent luu tri tri thuc bang logic menh de:

- `Pxy`: o `(x,y)` co Pit.
- `Wxy`: o `(x,y)` co Wumpus.
- `Bxy`: o `(x,y)` co Breeze.
- `Sxy`: o `(x,y)` co Stench.

Mot o duoc xem la an toan khi KB chung minh duoc dong thoi `~Pxy` va `~Wxy`.
Module `solver.py` dung Resolution Refutation de kiem tra `KB |= alpha`.
