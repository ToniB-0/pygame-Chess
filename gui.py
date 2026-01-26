import pygame
import os
from constants import *
from board import Board
from chatbox import ChatBox
from pieces import *

ASSET_PATH = "assets"

MOVE_DOT_COLOR = (20, 20, 20)
CAPTURE_RING_COLOR = (160, 40, 40)


class ChessGUI:
    def __init__(self, screen):
        self.screen = screen
        self.board = Board()
        self.chat = ChatBox()
        self.selected = None
        self.moves = []
        self.promoting = None
        self.promo_rects = []
        self.promo_hover = None

        self.font = pygame.font.SysFont("arial", 16, True)

        # ---- sprite loading ----
        self.sprites = {}
        self.load_sprites()

    # ---------------- SPRITES ----------------
    def load_sprites(self):
        for file in os.listdir(ASSET_PATH):
            if file.endswith(".png"):
                key = file.replace(".png", "")
                img = pygame.image.load(
                    os.path.join(ASSET_PATH, file)
                ).convert_alpha()
                self.sprites[key] = img

        self.chat.log(f"Loaded {len(self.sprites)} sprites")

    def get_sprite(self, piece, size):
        key = f"{piece.color}_{piece.__class__.__name__.upper()}"
        img = self.sprites.get(key)
        if not img:
            print("Missing sprite:", key)
            return None
        return pygame.transform.smoothscale(img, (int(size), int(size)))

    # ---------------- INPUT ----------------
    def click(self, pos):
        w, h = self.screen.get_size()
        board_w = int(min(w * 0.7, h))
        sq = board_w / 8
        board_y = (h - board_w) // 2
        x, y = pos

        # ---- promotion click ----
        if self.promoting:
            for i, rect in enumerate(self.promo_rects):
                if rect.collidepoint(pos):
                    pr, pc, color = self.promoting
                    cls = [Queen, Rook, Bishop, Knight][i]
                    choice = PROMOTION_CHOICES[i]

                    self.board.grid[pr][pc] = cls(
                        color + choice[:4].upper(), color, choice
                    )

                    self.chat.log(f"Pawn promoted to {choice}")
                    self.promoting = None
                    self.promo_rects = []
                    self.promo_hover = None
                    return

            self.chat.log("Promotion pending — click a choice")
            return

        # ---- chatbox click ----
        if x > board_w:
            self.chat.log("Clicked chatbox")
            return

        # ---- board click ----
        c = int(x // sq)
        r = int((y - board_y) // sq)

        if not (0 <= r < 8 and 0 <= c < 8):
            return

        self.chat.log(f"Clicked {FILES[c]}{RANKS[7-r]}")

        if self.selected and (r, c) in self.moves:
            sr, sc = self.selected
            p = self.board.grid[sr][sc]
            self.board.move(sr, sc, r, c)

            self.chat.log(
                f"{'White' if p.color == 'W' else 'Black'} {p.label} "
                f"{FILES[sc]}{RANKS[7-sr]} -> {FILES[c]}{RANKS[7-r]}"
            )

            if isinstance(p, Pawn) and (r == 0 or r == 7):
                self.promoting = (r, c, p.color)

            if self.board.is_checkmate(self.board.turn):
                self.chat.log("CHECKMATE")
            elif self.board.in_check(self.board.turn):
                self.chat.log("CHECK")

            self.selected = None
            self.moves = []
            return

        p = self.board.grid[r][c]
        if p and p.color == self.board.turn:
            self.selected = (r, c)
            self.moves = self.board.legal_moves(r, c)
            self.chat.log(f"Selected {p.label}")
        else:
            self.selected = None
            self.moves = []
            self.chat.log("Selection cleared")

    # ---------------- DRAW ----------------
    def draw(self):
        self.screen.fill(BLACK)

        w, h = self.screen.get_size()
        board_w = int(min(w * 0.7, h))
        sq = board_w / 8
        board_x = 0
        board_y = (h - board_w) // 2

        # ---- board ----
        for r in range(8):
            for c in range(8):
                color = LIGHT_SQUARE if (r + c) % 2 == 0 else DARK_SQUARE

                rect = pygame.Rect(
                    board_x + c * sq,
                    board_y + r * sq,
                    sq,
                    sq
                )

                pygame.draw.rect(self.screen, color, rect)

        

                # ---- selection glow ----
                if self.selected == (r, c):
                    pygame.draw.rect(
                        self.screen,
                        HIGHLIGHT_SELECTED,
                        rect,
                        4,
                        border_radius=6
                    )

                # ---- move indicators (draw once) ----
                if self.selected:
                    sr, sc = self.selected
                    piece = self.board.grid[sr][sc]

                    for rr, cc in self.moves:
                        move_rect = pygame.Rect(
                            board_x + cc * sq,
                            board_y + rr * sq,
                            sq,
                            sq
                        )

                        target = self.board.grid[rr][cc]

                        if target and target.color != piece.color:
                            pygame.draw.circle(
                                self.screen,
                                CAPTURE_RING_COLOR,
                                move_rect.center,
                                int(sq * 0.42),
                                4
                            )
                        else:
                            pygame.draw.circle(
                                self.screen,
                                MOVE_DOT_COLOR,
                                move_rect.center,
                                int(sq * 0.12)
                            )


                # ---- piece ----
                piece = self.board.grid[r][c]
                if piece:
                    sprite = self.get_sprite(piece, sq * 0.9)
                    if sprite:
                        sprite_rect = sprite.get_rect()
                        sprite_rect.midbottom = (
                            rect.centerx,
                            rect.bottom - int(sq * 0.05)
                        )
                        self.screen.blit(sprite, sprite_rect)

        # ---- chatbox ----
        self.chat.draw(self.screen, board_w, w - board_w, h)

        # ---- promotion overlay ----
        if self.promoting:
            overlay = pygame.Rect(
                board_w / 2 - 140,
                h / 2 - 110,
                280,
                220
            )

            pygame.draw.rect(self.screen, NAVY, overlay, border_radius=8)
            pygame.draw.rect(self.screen, WHITE, overlay, 2, border_radius=8)

            self.promo_rects = []
            mx, my = pygame.mouse.get_pos()
            self.promo_hover = None

            for i, cls in enumerate([Queen, Rook, Bishop, Knight]):
                option_rect = pygame.Rect(
                    overlay.x + 20,
                    overlay.y + 20 + i * 48,
                    overlay.width - 40,
                    40
                )

                if option_rect.collidepoint((mx, my)):
                    pygame.draw.rect(
                        self.screen,
                        HIGHLIGHT_SELECTED,
                        option_rect,
                        border_radius=6
                    )
                else:
                    pygame.draw.rect(
                        self.screen,
                        DARK_SQUARE,
                        option_rect,
                        border_radius=6
                    )

                temp_piece = cls(self.promoting[2], self.promoting[2], cls.__name__)
                sprite = self.get_sprite(temp_piece, 32)
                if sprite:
                    self.screen.blit(sprite, (option_rect.x + 8, option_rect.y + 4))

                label = self.font.render(cls.__name__, True, WHITE)
                self.screen.blit(label, (option_rect.x + 50, option_rect.y + 10))

                self.promo_rects.append(option_rect)
