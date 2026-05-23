import pygame, os, sys
from pygame.locals import *
from constants import *

pygame.init()

window = pygame.display.set_mode((Screen_Width, Screen_Height))

isaac_spritesheet = pygame.image.load(r"Assets/isaac_spritesheet.png").convert_alpha()
cellar_image = pygame.image.load(r"Assets/Cellar.png")
cellar_image = pygame.transform.scale(cellar_image, (Screen_Width, Screen_Height))
isaac_icon = pygame.image.load(r"Assets/Isaac_Icon.png").convert_alpha()

pygame.display.set_icon(isaac_icon)
pygame.display.set_caption("The Binding Of Isaac")

run = True

isaac_x = 100
isaac_y = 100

x_sprite = 0
y_sprite = 0

isaac_speed = 8

clock = pygame.time.Clock()

while run:
    window.fill((255, 255, 255))
    clock.tick(60)

    isaac_frame = isaac_spritesheet.subsurface(96 * int(x_sprite), 64 * int(y_sprite), 96, 64)
    isaac_frame = pygame.transform.scale(isaac_frame, (96*2, 64*2))
    isaac_rect = isaac_frame.get_rect(center=(isaac_x, isaac_y))

    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
            sys.exit()

        if keys[pygame.K_w]:
            isaac_y -= isaac_speed
            y_sprite = 3
            if x_sprite >= 2: 
                x_sprite = 0
            else: 
                x_sprite += 0.3

        if keys[pygame.K_a]:
            isaac_x -= isaac_speed
            y_sprite = 1
            if x_sprite >= 2: 
                x_sprite = 0
            else: 
                x_sprite += 0.3
            
        if keys[pygame.K_s]:
            isaac_y += isaac_speed
            y_sprite = 0
            if x_sprite >= 2: 
                x_sprite = 0
            else: 
                x_sprite += 0.3

        if keys[pygame.K_d]:
            isaac_x += isaac_speed
            y_sprite = 2
            if x_sprite >= 2: 
                x_sprite = 0
            else: 
                x_sprite += 0.3

    window.blit(cellar_image, (0, 0))
    window.blit(isaac_frame, isaac_rect)
    pygame.display.flip()