# ==========================================
# PHẦN 1: CỦA VĂN MẠNH (Định nghĩa các lớp)
# ==========================================

class Cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.has_pit = False
        self.has_wumpus = False
        self.has_gold = False
        self.breeze = False
        self.stench = False
        self.is_safe = False
        self.visited = False

class Agent:
    def __init__(self, start_x, start_y):
        self.x = start_x
        self.y = start_y
        self.has_gold = False
        self.is_alive = True
        self.percepts = {'Breeze': False, 'Stench': False}

class World:
    def __init__(self, size=4):
        self.size = size
        self.grid = []  
        self.agent = None

    def set_agent(self, agent):
        self.agent = agent
# ==========================================
# PHẦN 2: CỦA KHIÊM NGUYỄN (Khởi tạo ma trận)
# ==========================================
def init_wumpus_world(map_id=0):
    """
    Khởi tạo bản đồ Wumpus World 4x4.
    Trả về đối tượng World đã được nạp dữ liệu.
    """

    world = World(size=4)
    world.grid = [
        [Cell(x, y) for y in range(world.size)]
        for x in range(world.size)
    ]

    if map_id == 0:
        world.grid[0][2].has_wumpus = True
        world.grid[1][0].has_pit = True
        world.grid[2][3].has_pit = True
        world.grid[0][3].has_gold = True
        for x in range(world.size):
            for y in range(world.size):

                if world.grid[x][y].has_pit:

                    directions = [(-1, 0), (1, 0),
                                  (0, -1), (0, 1)]

                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy

                        if 0 <= nx < world.size and 0 <= ny < world.size:
                            world.grid[nx][ny].breeze = True
        for x in range(world.size):
            for y in range(world.size):

                if world.grid[x][y].has_wumpus:

                    directions = [(-1, 0), (1, 0),
                                  (0, -1), (0, 1)]

                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy

                        if 0 <= nx < world.size and 0 <= ny < world.size:
                            world.grid[nx][ny].stench = True

    agent = Agent(3, 2)
    world.set_agent(agent)
    
    world.grid[3][2].is_safe = True
    world.grid[3][2].visited = True

    return world
