import pygame
import numpy as np
from stuff import player, shadow, yes

map = np.array([[1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 1, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0 ,0, 0, 0, 0, 0, 1],
                [1, 1, 1, 1, 1, 0, 0, 0, 1],
                [1, 0, 0 ,0, 0, 0, 0, 0, 1],
                [1, 0, 0 ,0, 0, 0, 0, 0, 1],
                [1, 0, 0 ,0, 0, 0, 0, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1]])

run = True
winDim = (800, 800)
fov = 75
rays_numb = 50
ray_length = 300
wall_height = 50
block_size = 50

player_coords = [75, 75]

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode(winDim)
pygame.display.set_caption('The Abyss')
    
player = player(player_coords, 2, 2, 0)

map_dict = {}

line=0
for i in map:
    element=0       
    for j in i:
        if j == 1:
            map_dict[(line, element)] = pygame.Rect(element*block_size, line*block_size, block_size, block_size)
        element +=1
    line+=1

while run:
    clock.tick(60) # limits 60 fps
    print(clock.get_fps())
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
    if keys[pygame.K_DOWN] or keys[pygame.K_s] and player.hitbox(map_dict, player.future_move(-1)) == False:
        player.move(axis=-1)

    #2D test
    '''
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

    rays_angle = fov/rays_numb

    rays_dict = {}

    length = (ray_length+block_size*2)//block_size
    width = winDim[1]//rays_numb
    
    for r in range(0, rays_numb):
        angle = np.deg2rad(r*rays_angle) - np.deg2rad(fov/2) + np.deg2rad(player.angle)
        coord_line_x = player.coords[0] + ray_length*np.cos(angle)
        coord_line_y = player.coords[1] + ray_length*np.sin(angle)
        cos = np.cos(angle)
        sin = np.sin(angle)
        '''
        if cos >= 0 and sin >= 0:
            temp_keys = {(player.coords[0]//block_size + j, player.coords[1]//block_size - length + i): 0 for j in yes(cos, length)
                                                                                                        for i in yes(sin, length)}
        elif cos <= 0 and sin >= 0:
            temp_keys = {(player.coords[0]//block_size - length + j, player.coords[1]//block_size - length + i): 0 for j in yes(cos, length)
                                                                                                                for i in yes(sin, length)}

        elif cos <= 0 and sin <= 0:
            temp_keys = {(player.coords[0]//block_size - length + j, player.coords[1]//block_size + i): 0 for j in yes(cos, length)
                                                                                                        for i in yes(sin, length)}

        elif cos >= 0 and sin <= 0:
            temp_keys = {(player.coords[0]//block_size + j, player.coords[1]//block_size + i): 0 for j in yes(cos, length)
                                                                                                for i in yes(sin, length)}
        '''


        temp_keys = {(player.coords[0]//block_size - length + j, player.coords[1]//block_size - length + i): 0 for i in range(0, (length*2)) for j in range(0, (length*2))}
        

        temp_dict = {x:map_dict[x] for x in map_dict
                                    if x in temp_keys}
                                    
        for i in temp_dict.values():
            collision = i.clipline(player.coords, (coord_line_x, coord_line_y))
            if r not in rays_dict:
                rays_dict[r] = (coord_line_x, coord_line_y)
            if collision:
                if np.sqrt((player.coords[0] - collision[0][0])**2 + (player.coords[1] - collision[0][1])**2) < np.sqrt((player.coords[0] - rays_dict[r][0])**2 + (player.coords[1] - rays_dict[r][1])**2):
                    rays_dict[r] = collision[0]

        pygame.draw.rect(screen, shadow([140, 140, 140], np.sqrt((player.coords[0] - rays_dict[r][0])**2 + (player.coords[1] - rays_dict[r][1])**2), block_size), (r*width, 0, r*width + width, winDim[0]))

    pygame.display.update()

pygame.quit()
exit()
