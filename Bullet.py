import pygame
from settings import YELLOW, BULLET_W,BULLET_H,BULLET_SPEED


class Bullet:
    def __init__(self, x,y):
        self.react = pygame.Rect(x - BULLET_W // 2, y, BULLET_W, BULLET_H)
        self.speed = BULLET_SPEED

    def update(self):
        self.rect.y -= self.speed
        def draw(self,surface):
            pygame.draw.rect(self.screen, YELLOW, self.react)
