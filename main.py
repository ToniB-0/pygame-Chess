import pygame
from constants import *
from gui import ChessGUI

pygame.init()
screen=pygame.display.set_mode((1000,640),pygame.RESIZABLE)
pygame.display.set_caption("Chess Engine")
clock=pygame.time.Clock()
gui=ChessGUI(screen)

running=True
while running:
    clock.tick(FPS)
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            running=False
        elif e.type==pygame.MOUSEBUTTONDOWN:
            gui.click(e.pos)
        elif e.type==pygame.MOUSEWHEEL:
            gui.chat.handle_scroll(-e.y*20)
        elif e.type==pygame.KEYDOWN:
            if e.key==pygame.K_z and (e.mod&pygame.KMOD_CTRL or e.mod&pygame.KMOD_META):
                gui.board.undo()
                gui.chat.log("Undo")

    gui.draw()
    pygame.display.flip()

pygame.quit()
