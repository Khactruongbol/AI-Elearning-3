def get_adjacent_cells(x, y, width=4, height=4):
    """
    Phân tích và trả về tập hợp các ô kề cận hợp lệ của vị trí (x, y).
    Mặc định cho lưới 4x4.
    Ví dụ: get_adjacent_cells(3, 2) sẽ trả về [(3, 3), (3, 1), (2, 2), (4, 2)]
    """
    adjacent = []
    # Lên
    if y < height:
        adjacent.append((x, y + 1))
    # Xuống
    if y > 1:
        adjacent.append((x, y - 1))
    # Trái
    if x > 1:
        adjacent.append((x - 1, y))
    # Phải
    if x < width:
        adjacent.append((x + 1, y))
    return adjacent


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
        # Sắp xếp để output nhất quán
        if not self.literals:
            return "[]"
        return " OR ".join(sorted(list(self.literals)))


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
                # Tạo mệnh đề mới bằng cách hợp nhất các literal và loại bỏ cặp đối ngẫu
                new_clause_literals = (c1.literals - {literal}).union(c2.literals - {neg_literal})
                resolvents.append(Clause(new_clause_literals))
        return resolvents

    @staticmethod
    def entails(kb, alpha, trace=False):
        """
        Kiểm tra: KB |= alpha bằng Resolution Refutation.
        """
        if trace:
            print(f"\n===== TRACE: Đang kiểm tra KB |= {alpha} =====")

        # Tạo một bản sao của các mệnh đề từ KB để không thay đổi KB gốc
        clauses = kb.get_clauses()[:]
        
        # Thêm mệnh đề phủ định của alpha vào danh sách
        neg_alpha_clause = Clause({ResolutionEngine.negate(alpha)})
        clauses.append(neg_alpha_clause)

        if trace:
            print(f"Đã thêm mệnh đề phủ định của alpha vào KB: {{{neg_alpha_clause}}}")
            print("KB hiện tại:")
            for i, c in enumerate(clauses):
                print(f"  {i+1}: {c}")
            print("-" * 30)

        while True:
            newly_derived_clauses = []
            n = len(clauses)
            
            # Tạo các cặp mệnh đề để phân giải
            pairs = [(clauses[i], clauses[j]) for i in range(n) for j in range(i + 1, n)]

            for c1, c2 in pairs:
                resolvents = ResolutionEngine.resolve(c1, c2)

                for r in resolvents:
                    # Kiểm tra mệnh đề rỗng (mâu thuẫn)
                    if not r.literals:
                        if trace:
                            print(f"Phân giải ({c1}) và ({c2}) -> Mệnh đề rỗng [].")
                            print("Phát hiện mâu thuẫn!")
                            print(f"KẾT LUẬN: KB entails {alpha}")
                            print("============================================\n")
                        return True

                    # Kiểm tra xem mệnh đề mới có thực sự mới không
                    is_new = all(r.literals != c.literals for c in clauses) and \
                             all(r.literals != nc.literals for nc in newly_derived_clauses)

                    if is_new:
                        if trace:
                            print(f"Phân giải ({c1}) và ({c2}) -> {{{r}}}")
                        newly_derived_clauses.append(r)

            # Nếu không có mệnh đề mới nào được tạo ra, không thể chứng minh
            if not newly_derived_clauses:
                if trace:
                    print("Không thể tạo ra mệnh đề mới.")
                    print(f"KẾT LUẬN: KB KHÔNG entails {alpha}")
                    print("============================================\n")
                return False

            if trace:
                print("Các mệnh đề mới được thêm vào KB:")
                for c in newly_derived_clauses:
                    print(f"  + {{{c}}}")
                print("-" * 30)

            # Thêm các mệnh đề mới vào danh sách để tiếp tục vòng lặp
            clauses.extend(newly_derived_clauses)


class AgentSolver:
    def __init__(self, trace=False):
        self.kb = KnowledgeBase()
        self.trace = trace

    def add_fact(self, fact):
        """
        Thêm một sự thật vào KB.
        Ví dụ: add_fact("~P11")
        """
        self.kb.tell(Clause({fact}))

    def add_rule(self, literals):
        """
        Thêm một luật (mệnh đề) vào KB.
        Ví dụ: add_rule(["~B11", "P12", "P21"])
        """
        self.kb.tell(Clause(set(literals)))

    def entails(self, proposition):
        return ResolutionEngine.entails(self.kb, proposition, self.trace)

    def is_safe(self, x, y):
        """
        Kiểm tra một ô có an toàn không (không có Wumpus và không có Bẫy).
        """
        pit = f"P{x}{y}"
        wumpus = f"W{x}{y}"

        if self.trace:
            print(f"\n--- Bắt đầu kiểm tra an toàn cho ô ({x},{y}) ---")

        # KB |= ~Pxy
        no_pit = self.entails("~" + pit)
        # KB |= ~Wxy
        no_wumpus = self.entails("~" + wumpus)

        is_safe = no_pit and no_wumpus

        if self.trace:
            print(f"Kết quả kiểm tra an toàn cho ({x},{y}): Không có bẫy = {no_pit}, Không có Wumpus = {no_wumpus}")
            print(f"-> Ô ({x},{y}) an toàn: {is_safe}")
            print(f"--- Kết thúc kiểm tra an toàn cho ô ({x},{y}) ---\n")

        return is_safe

    def is_safe_move(self, x, y):
        """
        Kiểm tra xem việc di chuyển đến ô (x, y) có an toàn không.
        Một di chuyển là an toàn nếu ô đích được chứng minh là không có bẫy và không có Wumpus.
        """
        return self.is_safe(x, y)

    def print_kb(self):
        print("\n===== KNOWLEDGE BASE =====")
        for clause in self.kb.get_clauses():
            print(clause)
        print("==========================")
