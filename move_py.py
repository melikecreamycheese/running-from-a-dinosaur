import pygame
import time
import random
import os, sys

def resource_path(relative_path):
    # When running as EXE
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    # When running from source
    return os.path.join(os.path.abspath("."), relative_path)

#this is the startup
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((1920, 1080)) #screen size
clock = pygame.time.Clock() #fps
running = True

x, y = 900, 500 #player and box
count = 0
set_count = 100
box_colour = "blue"
b_x, b_y = 400, 400
score = 0

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

#assets
sound_effect = pygame.mixer.Sound(resource_path("pop.mp3"))
image_dino = pygame.image.load(resource_path("dino.jpg"))

#dino
image_rect = image_dino.get_rect()
dino_x, dino_y = 1500, 700
dino_size = pygame.transform.scale(image_dino, (180, 180)) #size of the dino



while running:
    font = pygame.font.Font(None, 100)
    dino_collide = dino_size.get_rect(center = (dino_x + 90, dino_y + 90)) # half the size of the dino to make collision work
    for event in pygame.event.get(): #quit detection
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()

    if keys[pygame.K_d]: # player movement
        x = x + 10
    if keys[pygame.K_a]:
        x = x - 10
    if keys[pygame.K_w]:
        y = y - 10
    if keys[pygame.K_s]:
        y = y + 10

    if x - 50 > dino_x: # dino movement
        dino_x = dino_x + 4
    else:
        dino_x = dino_x - 4

    if y - 50 > dino_y:
        dino_y = dino_y + 4
    else:
        dino_y = dino_y - 4

    screen.fill("black") #set screen colour

    
    
    rect1 = pygame.draw.rect(screen, "red", (x, y, 90, 90))          #--  id for collision
    rect2 = pygame.draw.rect(screen, box_colour, (b_x, b_y, 90, 90)) #--|

    screen.blit(dino_size, (dino_x, dino_y))

    if rect1.colliderect(rect2): #detect if player toauch box then move box and add counter
        box_colour = "yellow"
        b_x = random.randrange(150, 1000)
        b_y = random.randrange(150, 700)
        score += 1
        sound_effect.play()
    else:
        box_colour = "blue"
    
    if rect1.colliderect(dino_collide):
        time.sleep(1)
        break

    score_text = font.render(f'Score: {score}', True, (255, 255, 255)) #text render
    screen.blit(score_text, (300, 150))

    pygame.display.flip()

    clock.tick(60) # set fps

pygame.quit() # pygame quit