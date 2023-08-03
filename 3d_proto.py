import pygame
import numpy as np
from stuff import player, shadow, yes

map = [[1, 1, 2, 1, 2, 1, 2, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 2],
                [1, 1, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0 ,0, 0, 0, 0, 0, 2],
                [1, 1, 2, 1, 2, 0, 0, 0, 1],
                [2, 0, 0 ,0, 0, 0, 0, 0, 2],
                [1, 0, 0 ,0, 0, 0, 0, 0, 1],
                [2, 0, 0 ,0, 0, 0, 0, 0, 2],
                [1, 1, 2, 1, 2, 1, 2, 1, 1]]

run = True
winDim = (800, 800)
fov = 90
rays_numb = 50
ray_length = 300
wall_height = 100
block_size = 50
chunk_size = 10

player_coords = [75, 75]

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode(winDim)
pygame.display.set_caption('The Abyss')
    
player = player(player_coords, 2, 2, 0)

map_dict = {}

map_dict = {(line, element): pygame.Rect(element*block_size, line*block_size, block_size, block_size) for line in range(0, len(map)) for element in range(0, len(map[0])) if map[line][element] == 1 or map[line][element] == 2}


while run:
    screen.fill('black')
    clock.tick(60) # limits 60 fps
    print(clock.get_fps())
    #temp_keys = {(player.coords[0]//block_size - chunk_size + j, player.coords[1]//block_size - chunk_size  + i): 0 for i in range(0, (chunk_size *2)) for j in range(0, (chunk_size *2))}
    #temp_dict = {x:map_dict[x] for x in map_dict
                                #if x in temp_keys}

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_q]:
        player.change_angle(axis=-1)
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player.change_angle(axis=1)
    if keys[pygame.K_UP] or keys[pygame.K_z] and player.hitbox(map_dict, player.future_move(1)) == False:
        player.move(axis=1)
        if keys[pygame.K_LSHIFT] and player.hitbox(map_dict, player.future_move(1)) == False:
            player.move(axis=1)

    if keys[pygame.K_DOWN] or keys[pygame.K_s] and player.hitbox(map_dict, player.future_move(-1)) == False:
        player.move(axis=-1)


    #2D test
    '''
    screen.fill('black')
    
    rays_angle = fov/rays_numb

    for r in range(0, rays_numb):
        rays_dict[r] = 0
    
    for i in map_dict.values():
        pygame.draw.rect(screen, 'grey', i)
        for r in range(0, rays_numb):
            coord_line_x = player.coords[0] + ray_length*np.cos(np.deg2rad(r*rays_angle) - np.deg2rad(fov/2) + np.deg2rad(player.angle))
            coord_line_y = player.coords[1] + ray_length*np.sin(np.deg2rad(r*rays_angle) - np.deg2rad(fov/2) + np.deg2rad(player.angle))
            collision = i.clipline(player.coords, (coord_line_x, coord_line_y))
            if rays_dict[r] == 0:
                rays_dict[r] = (coord_line_x, coord_line_y)
            elif collision:
                if np.sqrt((player.coords[0] - collision[0][0])**2 + (player.coords[1] - collision[0][1])**2) < np.sqrt((player.coords[0] - rays_dict[r][0])**2 + (player.coords[1] - rays_dict[r][1])**2):
                    rays_dict[r] = collision[0]
            


    for r in range(0, rays_numb):
        pygame.draw.line(screen, 'green', player.coords, (rays_dict[r][0], rays_dict[r][1]))

    pygame.draw.circle(screen, 'blue', player.coords, radius=10)
    pygame.draw.line(screen, 'blue', player.coords, (player.coords[0] + 15*np.cos(np.deg2rad(player.angle)), player.coords[1] + 15*np.sin(np.deg2rad(player.angle))), 5)
    
    '''

    #3D test

    rays_dict = {}
    rays_dict_color = {}
    
    rays_angle = fov/rays_numb

    width = winDim[1]//rays_numb
    
    for r in range(0, rays_numb):
        angle = np.deg2rad(r*rays_angle) - np.deg2rad(fov/2) + np.deg2rad(player.angle)
        coord_line_x = player.coords[0] + ray_length*np.cos(angle)
        coord_line_y = player.coords[1] + ray_length*np.sin(angle)
        cos = np.cos(angle)
        sin = np.sin(angle)

        color = [140, 140, 140]
                                    
        for key, i in map_dict.items():
            collision = i.clipline(player.coords, (coord_line_x, coord_line_y))
            if r not in rays_dict:
                rays_dict[r] = (coord_line_x, coord_line_y)
                if map[key[0]][key[1]] == 2:
                        color = [140, 0, 0]
            if collision:
                if np.sqrt((player.coords[0] - collision[0][0])**2 + (player.coords[1] - collision[0][1])**2) < np.sqrt((player.coords[0] - rays_dict[r][0])**2 + (player.coords[1] - rays_dict[r][1])**2):
                    if map[key[0]][key[1]] == 2:
                        color = [140, 0, 0]
                    rays_dict[r] = collision[0]

        dist = np.sqrt((player.coords[0] - rays_dict[r][0])**2 + (player.coords[1] - rays_dict[r][1])**2)
        
        pygame.draw.rect(screen, shadow(color, dist, ray_length), (r*width, wall_height, r*width + width, winDim[0]/2 + wall_height))

    
    pygame.display.update()

pygame.quit()
exit()
