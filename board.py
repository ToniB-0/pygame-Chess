import copy
from pieces import *

class Board:
    def __init__(self):
        self.grid = [[None]*8 for _ in range(8)]
        self.turn = "W"
        self.history = []
        self.setup()

    def setup(self):
        for c in range(8):
            self.grid[6][c] = Pawn("WPAW","W","Pawn")
            self.grid[1][c] = Pawn("BPAW","B","Pawn")

        back = [Rook,Knight,Bishop,Queen,King,Bishop,Knight,Rook]
        names = ["ROOK","KNIG","BSH","QUEE","KING","BSH","KNIG","ROOK"]
        labels = ["Rook","Knight","Bishop","Queen","King","Bishop","Knight","Rook"]

        for c,cls in enumerate(back):
            self.grid[7][c] = cls("W"+names[c],"W",labels[c])
            self.grid[0][c] = cls("B"+names[c],"B",labels[c])

    # ---------- helpers ----------
    def in_bounds(self,r,c): return 0<=r<8 and 0<=c<8
    def is_empty(self,r,c): return self.in_bounds(r,c) and self.grid[r][c] is None
    def has_enemy(self,r,c,col): return self.grid[r][c] and self.grid[r][c].color!=col
    def has_friendly(self,r,c,col): return self.grid[r][c] and self.grid[r][c].color==col

    def slide(self,r,c,col,dirs):
        m=[]
        for dr,dc in dirs:
            rr,cc=r+dr,c+dc
            while self.in_bounds(rr,cc):
                if self.grid[rr][cc] is None:
                    m.append((rr,cc))
                elif self.grid[rr][cc].color!=col:
                    m.append((rr,cc)); break
                else: break
                rr+=dr; cc+=dc
        return m

    # ---------- check logic ----------
    def king_pos(self,color):
        for r in range(8):
            for c in range(8):
                p=self.grid[r][c]
                if p and isinstance(p,King) and p.color==color:
                    return r,c

    def in_check(self,color):
        kr,kc=self.king_pos(color)
        for r in range(8):
            for c in range(8):
                p=self.grid[r][c]
                if p and p.color!=color:
                    if (kr,kc) in p.get_moves(self,r,c):
                        return True
        return False

    def legal_moves(self, r, c):
        p = self.grid[r][c]
        if not p:
            return []

        legal = []

        snapshot_grid = copy.deepcopy(self.grid)
        snapshot_turn = self.turn

        for rr, cc in p.get_moves(self, r, c):
            self.grid[rr][cc] = p
            self.grid[r][c] = None

            if not self.in_check(p.color):
                legal.append((rr, cc))

            self.grid = copy.deepcopy(snapshot_grid)
            self.turn = snapshot_turn

        return legal


    def has_legal_move(self,color):
        for r in range(8):
            for c in range(8):
                p=self.grid[r][c]
                if p and p.color==color and self.legal_moves(r,c):
                    return True
        return False

    def is_checkmate(self,color):
        return self.in_check(color) and not self.has_legal_move(color)

    # ---------- move ----------
    def save(self):
        self.history.append((copy.deepcopy(self.grid), self.turn))
        if len(self.history)>10:
            self.history.pop(0)

    def undo(self):
        if self.history:
            self.grid,self.turn=self.history.pop()

    def move(self,r1,c1,r2,c2):
        self.save()
        self.grid[r2][c2]=self.grid[r1][c1]
        self.grid[r1][c1]=None
        self.turn="B" if self.turn=="W" else "W"    






