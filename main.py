import pygame
from constants import *
from gui import ChessGUI

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    pygame.display.set_caption("Python Chess (pygame)")
    clock = pygame.time.Clock()

    gui = ChessGUI(screen)

    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                gui.handle_click(event.pos)

            elif event.type == pygame.KEYDOWN:
                if (event.key == pygame.K_z and
                   (event.mod & pygame.KMOD_CTRL or event.mod & pygame.KMOD_META)):
                    gui.board.undo()
                    gui.selected = None
                    gui.moves = []

        gui.draw()
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
