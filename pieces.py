class Piece:
    def __init__(self, name, color, label):
        self.name = name
        self.color = color
        self.label = label

    def get_moves(self, board, r, c):
        return []


class Pawn(Piece):
    def get_moves(self, board, r, c):
        moves = []
        d = -1 if self.color == "W" else 1
        start = 6 if self.color == "W" else 1

        if board.is_empty(r + d, c):
            moves.append((r + d, c))
            if r == start and board.is_empty(r + 2 * d, c):
                moves.append((r + 2 * d, c))

        for dc in (-1, 1):
            rr, cc = r + d, c + dc
            if board.in_bounds(rr, cc) and board.has_enemy(rr, cc, self.color):
                moves.append((rr, cc))
        return moves


class Rook(Piece):
    def get_moves(self, board, r, c):
        return board.slide(r, c, self.color,
                           [(1, 0), (-1, 0), (0, 1), (0, -1)])


class Bishop(Piece):
    def get_moves(self, board, r, c):
        return board.slide(r, c, self.color,
                           [(1, 1), (1, -1), (-1, 1), (-1, -1)])


class Queen(Piece):
    def get_moves(self, board, r, c):
        return board.slide(
            r, c, self.color,
            [(1, 0), (-1, 0), (0, 1), (0, -1),
             (1, 1), (1, -1), (-1, 1), (-1, -1)]
        )


class Knight(Piece):
    def get_moves(self, board, r, c):
        moves = []
        for dr, dc in [
            (2, 1), (2, -1), (-2, 1), (-2, -1),
            (1, 2), (1, -2), (-1, 2), (-1, -2)
        ]:
            rr, cc = r + dr, c + dc
            if board.in_bounds(rr, cc) and not board.has_friendly(rr, cc, self.color):
                moves.append((rr, cc))
        return moves


class King(Piece):
    def get_moves(self, board, r, c):
        moves = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr or dc:
                    rr, cc = r + dr, c + dc
                    if board.in_bounds(rr, cc) and not board.has_friendly(rr, cc, self.color):
                        moves.append((rr, cc))
        return moves
