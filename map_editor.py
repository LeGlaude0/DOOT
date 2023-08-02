import pygame
import numpy as np

pygame.init()

winDim = (800,800)
screen = pygame.display.set_mode(winDim)

run = True
clock = pygame.time.Clock()

width = int(input('Enter the width of the map: '))
height = int(input('Enter the height of the map: '))

block_size = winDim[0]//width

map = []

for i in range(0, height):
    map.append([])
    for j in range(0, width):
        if i == 0 or i == height-1 or j == 0 or j == width-1:
            map[i].append(1)
        else:
            map[i].append(0)
    
print(map)

pressed = False

while run:
    clock.tick(60) # limits 60 fps
    screen.fill('black')
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            #pressed = True
        #if event.type == pygame.MOUSEBUTTONUP:
            #pressed = False
        #if pygame.mouse.get_pressed()[0] and pressed:
            line=0
            for i in map:
                element=0
                for j in i:
                    mouse_coords = pygame.mouse.get_pos()
                    if pygame.Rect(element*block_size, line*block_size, block_size, block_size).collidepoint(mouse_coords[0], mouse_coords[1]):
                        if j == 1:
                            map[line][element] = 0
                        else:
                            map[line][element] = 1
                    element+=1
                line+=1
    line=0
    for i in map:
        element=0
        for j in i:
            if j == 1:
                pygame.draw.rect(screen, 'grey', (element*block_size, line*block_size, block_size, block_size))
            element+=1
        line+=1

    pygame.display.flip()
    pygame.display.update()
    
print(map)
pygame.quit()
exit()