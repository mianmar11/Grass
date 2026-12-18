'''
Zaw Ye Yaint Naing

Purpose: The purpose of this program is to demonstrate Simple 2D grass.

Specification: This program create a simple grass visual 
that can interact with given object that can eiither be mouse, or an game object.

Technical Specification:
'''

from perlin_noise import PerlinNoise
import random
import pygame
from math import *
from pygame.math import Vector2 as vec2

pygame.init()
pygame.display.set_caption("2D Grass Simulation")

# Constants
WIDTH = 640     # SCREEN WIDTH
HEIGHT = 640    # SCREEN HEIGHT
GRID_SIZE = 32  # BACKGROUND GRID SIZE

# Grass Settings
GRASS_PROPERTIES = {
    "color" : (63, 155, 11),
    "size"  : [16, 64],
    "pivot" : (8, 64),  # Relative to the size (centered-bottom)
}

class Blade:
    def __init__(self, x, y):
        self.has_been_cut = False

        # Image & Surface
        # self.image = pygame.Surface(GRASS_PROPERTIES['size']).convert_alpha()
        # pygame.draw.rect(self.image, GRASS_PROPERTIES['color'], (0, 0, GRASS_PROPERTIES['size'][0], GRASS_PROPERTIES['size'][1]), 2)
        self.image = pygame.image.load('grass.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, GRASS_PROPERTIES['size'])

        self.shade = self.image.copy()
        self.shade.fill((0, 0, 0, 255))  # Black shade

        self.shadow = pygame.Surface((4, 6), pygame.SRCALPHA).convert_alpha()
        self.shadow.set_alpha(50)

        # Positions
        self.ori_pos = (x, y) # topleft position of the blade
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
        self.timing_offset = noise([self.x / WIDTH, self.y / HEIGHT]) * 2 * pi
        self.angle_at_rest = 0
        self.angle = 0
        self.angle_range = 30

    def draw(self, surf, camera_offset=[0, 0]):
        img, rect = rotate_on_pivot(self.image, self.angle, self.pivot_pos, self.center_pos)

        render_x = rect.x - camera_offset[0]
        render_y = rect.y - camera_offset[1]

        # Render the rotated image
        shade = pygame.transform.rotate(self.shade, self.angle)
        shade_amount = sin(self.angle / self.angle_range * pi / 2) * 100
        shade.set_alpha(shade_amount)
        img.blit(shade, (0, 0))
        
        surf.blit(img, (render_x, render_y))

    def draw_hitboxes(self, surf, camera_offset=[0, 0]):
        render_x = self.x + GRASS_PROPERTIES['pivot'][0] - camera_offset[0]
        render_y = self.y + GRASS_PROPERTIES['pivot'][1] - camera_offset[1]

        pygame.draw.circle(surf, 'yellow', (render_x, render_y), 4)
        # pygame.draw.rect(surf, 'red', (render_x, render_y, img.get_width(), img.get_height()), 2)

    def update(self, t, wind_force):
        ripple = sin(t * 2 + self.timing_offset) * wind_force      # small per-blade sway
        self.angle = ripple + self.angle_at_rest    # wind is about -0.5..0.5

# Purpose: Rotate an image centered to a pivot point
# Specification: This functions rottates an image, calculates the offset of the pivot point, and returns the rotated image and the corrected rect for rendering.
# Returns: Rotated image and corrected rect for rendering
def rotate_on_pivot(image: pygame.Surface, angle: float, pivot_pos: vec2|tuple, center_pos: vec2|tuple):
    surf = pygame.transform.rotate(image, angle)

    # offset = pivot_pos + (center_pos - pivot_pos).rotate(-angle)
    center_offset = pivot_pos + (center_pos - pivot_pos).rotate(-angle)
    rect = surf.get_rect(center=center_offset)

    return surf, rect

def CreateGrass(width, height, grid_size):
    return [Blade(i * grid_size, j * grid_size) for j in range(height // grid_size) for i in range(width // grid_size)]

def HandleGrass(grass, wind_force, t):
    for blade in grass:
        blade.draw(screen)
        # blade.draw_hitboxes(screen)

        blade.update(t, wind_force)

# ----------------------------------------------------------------------------------------
# Pygame Display Settings
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
isRunning = True

noise = PerlinNoise(octaves=4, seed=42)

grass = [Blade(WIDTH /2 - GRASS_PROPERTIES['pivot'][0], HEIGHT / 2 - GRASS_PROPERTIES['pivot'][1])]
grass = CreateGrass(WIDTH, HEIGHT, 16)
iTime = 0       # Time to use for grass sway motion
wind_force = 20 # Magnitude of wind force at given setting
wind_force_timer = pygame.USEREVENT + 1
pygame.time.set_timer(wind_force_timer, 2000)

print(len(grass), "blades of grass generated.")

while isRunning:
    dt = clock.tick(1000) / 1000

    # Handle Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            isRunning = False
            
        if event.type == wind_force_timer:
            wind_force += random.uniform(-2, 2)
            print(f"Wind Force Updated: {wind_force:.2f}")

    # Update Screen
    screen.fill((0, 0, 0))

    # Grass
    HandleGrass(grass, wind_force, iTime)

    iTime += 1 * dt
    pygame.display.flip()