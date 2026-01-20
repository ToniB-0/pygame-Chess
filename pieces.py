class Piece:
    def __init__(self, name, color):
        self.name = name
        self.color = color  # "W" or "B"

    def enemy(self):
        return "B" if self.color == "W" else "W"

    def get_moves(self, board, row, col):
        return []


class Pawn(Piece):
    def get_moves(self, board, row, col):
        moves = []
        direction = -1 if self.color == "W" else 1
        start_row = 6 if self.color == "W" else 1

        if board.is_empty(row + direction, col):
            moves.append((row + direction, col))
            if row == start_row and board.is_empty(row + 2 * direction, col):
                moves.append((row + 2 * direction, col))

        for dc in (-1, 1):
            r, c = row + direction, col + dc
            if board.in_bounds(r, c) and board.has_enemy(r, c, self.color):
                moves.append((r, c))

        return moves


class Rook(Piece):
    def get_moves(self, board, row, col):
        return board.slide_moves(row, col, self.color,
                                 [(1,0),(-1,0),(0,1),(0,-1)])


class Bishop(Piece):
    def get_moves(self, board, row, col):
        return board.slide_moves(row, col, self.color,
                                 [(1,1),(1,-1),(-1,1),(-1,-1)])


class Queen(Piece):
    def get_moves(self, board, row, col):
        return board.slide_moves(row, col, self.color,
                                 [(1,0),(-1,0),(0,1),(0,-1),
                                  (1,1),(1,-1),(-1,1),(-1,-1)])


class Knight(Piece):
    def get_moves(self, board, row, col):
        moves = []
        jumps = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]
        for dr, dc in jumps:
            r, c = row + dr, col + dc
            if board.in_bounds(r, c) and not board.has_friendly(r, c, self.color):
                moves.append((r, c))
        return moves


class King(Piece):
    def get_moves(self, board, row, col):
        moves = []
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr == dc == 0:
                    continue
                r, c = row + dr, col + dc
                if board.in_bounds(r, c) and not board.has_friendly(r, c, self.color):
                    moves.append((r, c))
        return moves
