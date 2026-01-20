import copy
from pieces import *

class Board:
    def __init__(self):
        self.grid = [[None for _ in range(8)] for _ in range(8)]
        self.turn = "W"
        self.history = []
        self.setup()

    def setup(self):
        for c in range(8):
            self.grid[6][c] = Pawn("WPAW", "W")
            self.grid[1][c] = Pawn("BPAW", "B")

        back = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
        names = ["ROOK","KNIG","BSH","QUEE","KING","BSH","KNIG","ROOK"]

        for c, cls in enumerate(back):
            self.grid[7][c] = cls("W" + names[c], "W")
            self.grid[0][c] = cls("B" + names[c], "B")

    def save_state(self):
        self.history.append((copy.deepcopy(self.grid), self.turn))
        if len(self.history) > 10:
            self.history.pop(0)

    def undo(self):
        if self.history:
            self.grid, self.turn = self.history.pop()

    def move(self, r1, c1, r2, c2):
        self.save_state()
        self.grid[r2][c2] = self.grid[r1][c1]
        self.grid[r1][c1] = None
        self.turn = "B" if self.turn == "W" else "W"

    def in_bounds(self, r, c):
        return 0 <= r < 8 and 0 <= c < 8

    def is_empty(self, r, c):
        return self.in_bounds(r, c) and self.grid[r][c] is None

    def has_enemy(self, r, c, color):
        return self.grid[r][c] and self.grid[r][c].color != color

    def has_friendly(self, r, c, color):
        return self.grid[r][c] and self.grid[r][c].color == color

    def slide_moves(self, row, col, color, directions):
        moves = []
        for dr, dc in directions:
            r, c = row + dr, col + dc
            while self.in_bounds(r, c):
                if self.grid[r][c] is None:
                    moves.append((r, c))
                elif self.grid[r][c].color != color:
                    moves.append((r, c))
                    break
                else:
                    break
                r += dr
                c += dc
        return moves
