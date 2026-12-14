import pygame as pg
import config as c
import pygame.key
from entity import Entity
pygame.init()

screen = pygame.display.set_mode((c.WIDTH, c.HEIGHT))
pygame.display.set_caption(c.CAPTION)
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if pygame.key.get_pressed()[pg.K_ESCAPE]:
        running = False

    screen.fill("black")

    pygame.display.flip()
    clock.tick(60)  # limits FPS to 60

pygame.quit()
