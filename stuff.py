import numpy as np
import pygame

class player():

    def __init__(self, player_coords, speed, angular_speed, angle):
        self.coords = player_coords
        self.speed = speed
        self.angular_speed = angular_speed
        self.angle = angle

    def move(self, axis=0):
        '''Values usable for axis: -1, 0, 1\n
           Otherwise it'll break.'''
        self.coords = [self.coords[0] + axis*self.speed*np.cos(np.deg2rad(self.angle)), self.coords[1] + axis*self.speed*np.sin(np.deg2rad(self.angle))]
        return self.coords
    
    def future_move(self, axis=0):
        return [self.coords[0] + axis*self.speed*np.cos(np.deg2rad(self.angle)), self.coords[1] + axis*self.speed*np.sin(np.deg2rad(self.angle))]

    def change_angle(self, axis=0):
        self.angle = self.angle + axis*self.angular_speed
    
    def hitbox(self, map_dict, futur_coords):
        for i in map_dict.values():
            if pygame.Rect.colliderect(i, pygame.Rect(futur_coords[0] - 10, futur_coords[1] - 10, 20, 20)) == True:
                return True          
        return False
    
def shadow(color, distance, block_size):
    new_color = (max(0, color[0] - ((distance*block_size)/color[0]/4)),max(0, color[1] - ((distance*block_size)/color[1]/4)),max(0, color[2] - ((distance*block_size)/color[2]/4)))
    
    return tuple(new_color)

def yes(nbr, length):
    if nbr < 0:
        return range(-length, 0)
    else:
        return(0, length)
