import pygame
from constants import *

class ChatBox:
    def __init__(self):
        self.messages=[]
        self.scroll=0
        self.font=pygame.font.SysFont("arial",16)

    def log(self,msg):
        print(msg)
        self.messages.append(msg)

    def handle_scroll(self,dy):
        self.scroll=max(0,self.scroll+dy)

    def draw(self,screen,x,w,h):
        pygame.draw.rect(screen,NAVY,(x,0,w,h))
        y=10-self.scroll
        for m in self.messages:
            txt=self.font.render(m,True,WHITE)
            screen.blit(txt,(x+10,y))
            y+=20
