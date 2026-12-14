import pygame as pg
import config as c
import pygame.key
from entity.entity import Entity
from util.dt import Dt

pygame.init()
Dt()

screen = pygame.display.set_mode((c.WIDTH, c.HEIGHT))
pygame.display.set_caption(c.CAPTION)
clock = pygame.time.Clock()
running = True
enemy_1=Entity("assets/textures/entity/Test_picture.png")
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if pygame.key.get_pressed()[pg.K_ESCAPE]:
        running = False

    screen.fill("black")
    enemy_1.update(screen)
    pygame.display.flip()
    print()
    Dt().inst().tick()
    clock.tick(Dt().inst().dt)

pygame.quit()