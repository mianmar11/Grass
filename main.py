'''
Zaw Ye Yaint Naing

Purpose: The purpose of this program is to demonstrate 2D grass.

Specification: This program create a simple grass visual 
that can interact with given object that can eiither be mouse, or an game object.

Technical Specification:
'''

import pygame
from math import *
from pygame.math import Vector2 as vec2

pygame.init()

# Constants
WIDTH = 320     # SCREEN WIDTH
HEIGHT = 320    # SCREEN HEIGHT
GRID_SIZE = 32  # BACKGROUND GRID SIZE

# Settings
screen = pygame.display.set_mode((320, 320))
clock = pygame.time.Clock()
isRunning = True

# Grass Settings
GRASS_PROPERTIES = {
    "color" : '#3F9B0B',
    "size"  : [16, 64],
    "pivot" : (8, 64),  # Relative to the size (centered-bottom)
}

class Blade:
    def __init__(self):
        # Image & Surface
        self.image = pygame.Surface(GRASS_PROPERTIES['size']).convert_alpha()
        self.image.fill(GRASS_PROPERTIES['color'])
        self.ori_pos = ( # topleft
            WIDTH/2 - 8, 
            HEIGHT/2 - 32
        ) 

        # Positions
        self.x, self.y = self.ori_pos
        self.rect = self.image.get_rect(topleft=(self.x, self.y))

        self.pivot = vec2(GRASS_PROPERTIES['pivot'][0], GRASS_PROPERTIES['pivot'][1])
        self.pivot_pos = vec2(self.rect.topleft) + self.pivot

        # Motion
        self.offset = 0
        self.offset_vel = 0
        self.angle = 0
        self.angular_speed = 100
        self.angular_vel = 0

    def draw(self, surf, camera_offset=[0, 0]):
        img, rect = rotate_on_pivot(self.image, self.angle, self.pivot_pos, vec2(self.rect.center))

        render_x = rect.x - camera_offset[0]
        render_y = rect.y - camera_offset[1]

        surf.blit(img, (render_x, render_y))
        pygame.draw.rect(surf, 'red', (render_x, render_y, img.get_width(), img.get_height()), 2)

    def draw_hitboxes(self, surf, camera_offset=[0, 0]):
        render_x = self.x + GRASS_PROPERTIES['pivot'][0] - camera_offset[0]
        render_y = self.y + GRASS_PROPERTIES['pivot'][1] - camera_offset[1]

        pygame.draw.circle(surf, 'yellow', (render_x, render_y), 4)
    
    def update(self, t, dt):
        pass


def rotate_on_pivot(image: pygame.Surface, angle: float, pivot: vec2, center_pos: vec2):
    surf = pygame.transform.rotate(image, angle)
    offset = pivot + (center_pos - pivot).rotate(-angle)
    rect = surf.get_rect(center=offset)

    return surf, rect

grass = [Blade() for i in range(1)]
iTime = 0

while isRunning:
    dt = clock.tick(60) / 1000
    # Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False

    # Update Screen
    screen.fill((0, 0, 0))

    # Draw Background
    for i in range(WIDTH//GRID_SIZE):
        for j in range(HEIGHT//GRID_SIZE):
            pygame.draw.rect(screen, (30, 30, 30), (i * GRID_SIZE, j * GRID_SIZE, GRID_SIZE, GRID_SIZE), 1)

    # Grass
    for blade in grass:
        # Draw Grass
        blade.draw(screen)
        blade.draw_hitboxes(screen)

        # Update Grass
        blade.update(iTime, dt)

    iTime += 1 * dt
    pygame.display.flip()