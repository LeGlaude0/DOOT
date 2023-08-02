import pygame
from random import choice, choices

pygame.init()

window = (1280,720)
numbers = [0, 1]
weights = [95, 5]

screen = pygame.display.set_mode(window)
clock = pygame.time.Clock()
running = True
color = choice(list(pygame.colordict.THECOLORS.keys()))
screen.fill(color)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if choices(numbers, weights)[0] == 0:
                color = choice(list(pygame.colordict.THECOLORS.keys()))
                screen.fill(color)
            else:
                imp = pygame.image.load("Game\\img\\cover2.jpg").convert()
                imp = pygame.transform.scale(imp, (1280, 720))
                screen.blit(imp, (0,0))

    pygame.display.set_caption('Give up on life')

    pygame.display.flip()

    clock.tick(60)  # limits 60 fps

pygame.quit()