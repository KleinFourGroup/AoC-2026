from typing import Literal

class Trace:
    row: int
    col: int
    connections: dict[Literal["N"] | Literal["E"] | Literal["S"] | Literal["W"], bool | None]
    def __init__(self, row: int, col: int, kind: str) -> None:
        self.row = row
        self.col = col
        if kind == "#":
            self.connections = {"N": False, "E": False, "S": False, "W": False}
        elif kind == ".":
            self.connections = {"N": None, "E": None, "S": None, "W": None}
        elif kind == "|":
            self.connections = {"N": True, "E": False, "S": True, "W": False}
        elif kind == "-":
            self.connections = {"N": False, "E": True, "S": False, "W": True}
        elif kind == "F":
            self.connections = {"N": False, "E": True, "S": True, "W": False}
        elif kind == "7":
            self.connections = {"N": False, "E": False, "S": True, "W": True}
        elif kind == "L":
            self.connections = {"N": True, "E": True, "S": False, "W": False}
        elif kind == "J":
            self.connections = {"N": True, "E": False, "S": False, "W": True}
        else:
            assert(False)
    def numConnections(self):
        sum = 0
        for key in self.connections:
            if self.connections[key] == True:
                sum += 1
        return sum
    def numPossible(self):
        sum = 0
        for key in self.connections:
            if self.connections[key] == True or self.connections[key] is None:
                sum += 1
        return sum
    def numUnknown(self):
        sum = 0
        for key in self.connections:
            if self.connections[key] is None:
                sum += 1
        return sum
    def kind(self):
        count = self.numConnections()
        if count == 0:
            if self.numPossible() == 0:
                return "#"
            else:
                return "."
        elif count == 2:
            if self.connections["N"] and self.connections["S"]:
                return "|"
            elif self.connections["N"] and self.connections["E"]:
                return "L"
            elif self.connections["N"] and self.connections["W"]:
                return "J"
            elif self.connections["S"] and self.connections["E"]:
                return "F"
            elif self.connections["S"] and self.connections["W"]:
                return "7"
            else:
                return "-"
        else:
            return "."
    def baseCost(self):
        kind = self.kind()
        if kind == "|":
            return 2
        elif kind == "-":
            return 3
        elif kind == "F":
            return 5
        elif kind == "7":
            return 7
        elif kind == "L":
            return 11
        elif kind == "J":
            return 13
        else:
            return 0
    def positionCost(self):
        return 1 + self.row + 1000 * self.col
    def cost(self):
        base = self.baseCost()
        return base * self.positionCost() if base > 0 else 0
    def setDir(self, dir: Literal["N"] | Literal["E"] | Literal["S"] | Literal["W"], value: bool | None):
        if not value is None:
            if self.connections[dir] is None:
                self.connections[dir] = value
                return True
            return self.connections[dir] == value
        return True
    def resolve(self, N: Trace | None, E: Trace | None, S: Trace | None, W: Trace | None):
        newTrace = Trace(self.row, self.col, ".")
        for dir in self.connections:
            newTrace.connections[dir] = self.connections[dir]
        if N is None:
            newTrace.connections["N"] = False
        elif not newTrace.setDir("N", N.connections["S"]):
            return False
        if E is None:
            newTrace.connections["E"] = False
        elif not newTrace.setDir("E", E.connections["W"]):
            return False
        if S is None:
            newTrace.connections["S"] = False
        elif not newTrace.setDir("S", S.connections["N"]):
            return False
        if W is None:
            newTrace.connections["W"] = False
        elif not newTrace.setDir("W", W.connections["E"]):
            return False
        if newTrace.numConnections() == 2:
            for key in newTrace.connections:
                if newTrace.connections[key] is None:
                    newTrace.connections[key] = False
        possibilities = newTrace.numPossible()
        if possibilities == 2:
            for key in newTrace.connections:
                if newTrace.connections[key] is None:
                    newTrace.connections[key] = True
        elif possibilities < 2:
            for key in newTrace.connections:
                newTrace.connections[key] = False
        return newTrace
    def __repr__(self) -> str:
        return self.kind()
    def eq(self, value: Trace) -> bool:
        for dir in self.connections:
            if not self.connections[dir] == value.connections[dir]:
                return False
        return self.row == value.row and self.col == value.col

class Board:
    width: int
    height: int
    traces: list[list[Trace | None]]
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.traces = [[None for col in range(width)] for row in range(height)]
    def get(self, row: int, col: int):
        if row < 0 or row >= self.height or col < 0 or col >= self.width:
            return None
        return self.traces[row][col]
    def set(self, row: int, col: int, tr: Trace):
        self.traces[row][col] = tr
    def resolve(self):
        newBoard = Board(self.width, self.height)
        for row in range(self.height):
            for col in range(self.width):
                trace = self.traces[row][col]
                if not trace is None:
                    nt = trace.resolve(self.get(row - 1, col), self.get(row, col + 1), self.get(row + 1, col), self.get(row, col - 1))
                    if not nt == False:
                        newBoard.set(row, col, nt)
                    else:
                        return False
        return newBoard
    def cost(self):
        cost = 0
        for row in self.traces:
            for trace in row:
                if not trace is None:
                    cost += trace.cost()
        return cost
    def __repr__(self) -> str:
        return "\n".join(["".join([repr(tr) for tr in row]) + "\t" + "".join([f"{tr.numUnknown()}" for tr in row if not tr is None]) for row in self.traces])
    def eq(self, value: Board) -> bool:
        if self.width == value.width and self.height == value.height:
            for row in range(self.height):
                for col in range(self.width):
                    tr1 = self.get(row, col)
                    tr2 = value.get(row, col)
                    if tr1 is None or tr2 is None:
                        return False
                    elif not tr1.eq(tr2):
                        return False
            return True
        return False

def resolveBoard(board: Board):
    newBoard = board.resolve()
    while not newBoard == False and not board.eq(newBoard):
        # print("~~~~~")
        # print(newBoard)
        board = newBoard
        newBoard = board.resolve()
    return newBoard

def toBoard(instr: str):
    rows = instr.splitlines()
    width = len(rows[0])
    height = len(rows)
    board = Board(width, height)
    for row in range(height):
        for col in range(width):
            board.set(row, col, Trace(row, col, rows[row][col]))
    return board

TEST = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

def readInput():
    with open("input.txt") as fin:
        string = fin.read()
        return toBoard(string.strip())

if __name__ == "__main__":
    board = readInput()
    # print(board)
    board = resolveBoard(board)
    # print("~~~~~")
    # print(board)
    # print("~~~~~")
    if not board == False:
        print(board.cost())