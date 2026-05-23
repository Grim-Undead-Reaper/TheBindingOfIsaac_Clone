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
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            print(f"x = {pos[0]}, y = {pos[1]}")
            """
            bottom: x = 192, y = 539;
            top: x = 268, y = 107;
            right: x = 897, y = 324;
            """

        if keys[pygame.K_w]:
            
            y_sprite = 3

            if isaac_y > 84:
                isaac_y -= isaac_speed
            else:
                isaac_y += 0

            if x_sprite >= 2: 
                x_sprite = 0
            else: 
                x_sprite += 0.3

        if keys[pygame.K_a]:
            y_sprite = 1

            if isaac_x > 124:
                isaac_x -= isaac_speed
            else:
                isaac_x += 0

            if x_sprite >= 2: 
                x_sprite = 0
            else: 
                x_sprite += 0.3
            
        if keys[pygame.K_s]:
            y_sprite = 0

            if isaac_y < 500:
                isaac_y += isaac_speed
            else:
                isaac_y += 0

            if x_sprite >= 2: 
                x_sprite = 0
            else: 
                x_sprite += 0.3

        if keys[pygame.K_d]:
            y_sprite = 2

            if isaac_x < 884:
                isaac_x += isaac_speed
            else:
                isaac_x += 0

            if x_sprite >= 2: 
                x_sprite = 0
            else: 
                x_sprite += 0.3

        if keys[pygame.K_w] and keys[pygame.K_a] or keys[pygame.K_a] and keys[pygame.K_d] or keys[pygame.K_d] and keys[pygame.K_s] or keys[pygame.K_s] and keys[pygame.K_w]:
            isaac_speed = 4
        else:
            isaac_speed = 8

    window.blit(cellar_image, (0, 0))
    window.blit(isaac_frame, isaac_rect)
    pygame.display.flip()