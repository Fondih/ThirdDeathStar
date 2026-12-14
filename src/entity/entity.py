import pygame
class Entity:
    def __init__(self, img):
        self.img=pygame.image.load(img).convert()
        self.x=0
        self.y=0
    def update(self, screen):
        screen.blit(self.img, (self.x, self.y))
    def move(self):
        pass