'''
Zaw Ye Yaint Naing

Purpose: The purpose of this program is to demonstrate 2D grass.

Specification: This program create a simple grass visual 
that can interact with given object that can eiither be mouse, or an game object.

Technical Specification:
'''

from perlin_noise import PerlinNoise
import pygame
from math import *
from pygame.math import Vector2 as vec2

pygame.init()

# Constants
WIDTH = 320     # SCREEN WIDTH
HEIGHT = 320    # SCREEN HEIGHT
GRID_SIZE = 32  # BACKGROUND GRID SIZE

# Grass Settings
GRASS_PROPERTIES = {
    "color" : '#3F9B0B',
    "size"  : [16, 64],
    "pivot" : (8, 64),  # Relative to the size (centered-bottom)
}

class Blade:
    def __init__(self, x, y):
        # Image & Surface
        self.image = pygame.Surface(GRASS_PROPERTIES['size']).convert_alpha()
        # self.image.fill(GRASS_PROPERTIES['color'])
        pygame.draw.rect(self.image, GRASS_PROPERTIES['color'], (0, 0, GRASS_PROPERTIES['size'][0], GRASS_PROPERTIES['size'][1]), 2)
        self.ori_pos = ( # topleft
            x, 
            y
        ) 

        # Positions
        self.x, self.y = self.ori_pos
        self.rect = self.image.get_rect(topleft=(self.x, self.y))

        self.center_pos = vec2(
            self.x + GRASS_PROPERTIES['size'][0]/2,
            self.y + GRASS_PROPERTIES['size'][1]/2
        )
        self.pivot_pos = vec2(
            self.x + GRASS_PROPERTIES['pivot'][0],
            self.y + GRASS_PROPERTIES['pivot'][1]
        )

        # Motion
        self.angle = 0
        self.angle_range = 30

    def draw(self, surf, camera_offset=[0, 0]):
        img, rect = rotate_on_pivot(self.image, self.angle, self.pivot_pos, self.center_pos)

        render_x = rect.x - camera_offset[0]
        render_y = rect.y - camera_offset[1]

        surf.blit(img, (render_x, render_y))

    def draw_hitboxes(self, surf, camera_offset=[0, 0]):
        render_x = self.x + GRASS_PROPERTIES['pivot'][0] - camera_offset[0]
        render_y = self.y + GRASS_PROPERTIES['pivot'][1] - camera_offset[1]

        pygame.draw.circle(surf, 'yellow', (render_x, render_y), 4)
        # pygame.draw.rect(surf, 'red', (render_x, render_y, img.get_width(), img.get_height()), 2)
    
    def update(self, force, dt):
        self.angle = sin(force + self.y * 0.01 + self.x * 0.01) * self.angle_range
        # self.angle *= 0.9  # Damping

def rotate_on_pivot(image: pygame.Surface, angle: float, pivot_pos: vec2|tuple, center_pos: vec2|tuple):
    surf = pygame.transform.rotate(image, angle)

    # offset = pivot_pos + (center_pos - pivot_pos).rotate(-angle)
    center_offset = pivot_pos + (center_pos - pivot_pos).rotate(-angle)
    rect = surf.get_rect(center=center_offset)

    return surf, rect

# ----------------------------------------------------------------------------------------
# Pygame Display Settings
screen = pygame.display.set_mode((320, 320))
clock = pygame.time.Clock()
isRunning = True

grass = [Blade(WIDTH//2, HEIGHT//2) for i in range(1) for j in range(1)]
iTime = 0
noise = PerlinNoise(octaves=4, seed=42)
wind_force = 30
rel_wind_force = 0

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
    rel_wind_force = noise(iTime * 0.05) * wind_force
    for blade in grass:
        # Draw Grass
        blade.draw(screen)
        blade.draw_hitboxes(screen)

        # Update Grass
        blade.update(rel_wind_force, dt)

    iTime += 1 * dt
    pygame.display.flip()