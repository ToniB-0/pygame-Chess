import pygame
from constants import *
from board import Board

class ChessGUI:
    def __init__(self, screen):
        self.screen = screen
        self.board = Board()
        self.selected = None
        self.moves = []
        self.font = pygame.font.SysFont("arial", 16, bold=True)
        self.small_font = pygame.font.SysFont("arial", 10)

    def handle_click(self, pos):
        x, y = pos
        col = x // SQUARE_SIZE
        row = y // SQUARE_SIZE

        if self.selected and (row, col) in self.moves:
            sr, sc = self.selected
            self.board.move(sr, sc, row, col)
            self.selected = None
            self.moves = []
            return

        piece = self.board.grid[row][col]
        if piece and piece.color == self.board.turn:
            self.selected = (row, col)
            self.moves = piece.get_moves(self.board, row, col)
        else:
            self.selected = None
            self.moves = []

    def draw(self):
        for r in range(8):
            for c in range(8):
                base_color = LIGHT_SQUARE if (r + c) % 2 == 0 else DARK_SQUARE
                color = base_color

                if (r, c) in self.moves:
                    color = HIGHLIGHT_MOVE
                if self.selected == (r, c):
                    color = HIGHLIGHT_SELECTED

                rect = pygame.Rect(c*SQUARE_SIZE, r*SQUARE_SIZE,
                                   SQUARE_SIZE, SQUARE_SIZE)
                pygame.draw.rect(self.screen, color, rect)

                square = FILES[c] + RANKS[7 - r]
                label = self.small_font.render(square, True, GRAY)
                self.screen.blit(label, (rect.x+4, rect.bottom-14))

                piece = self.board.grid[r][c]
                if piece:
                    text_color = WHITE if piece.color == "W" else BLACK
                    label = self.font.render(piece.name, True, text_color)
                    self.screen.blit(label, label.get_rect(center=rect.center))
