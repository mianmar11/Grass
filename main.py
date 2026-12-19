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

        # Positions
        self.ori_pos = (x, y) # topleft position of the blade
        self.x, self.y = self.ori_pos
        self.rect = pygame.Rect(self.x, self.y, GRASS_PROPERTIES['size'][0], GRASS_PROPERTIES['size'][1])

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
        self.angle = 0
        self.angle_at_rest = 0

    def get_draw_offset(self, imgs, camera_offset=[0, 0]):
        if int(self.angle) not in imgs:
            # Add new rotated image if it doesn't exist yet
            imgs[(int(self.angle))] = pygame.transform.rotate(blade, self.angle)

            # Add shade based on the rotation angle
            shade = pygame.transform.rotate(shaded_blade, self.angle)
            shade_amount = sin(self.angle/90 * pi / 2) * 255
            shade.set_alpha(shade_amount)
            imgs[(int(self.angle))].blit(shade, (0, 0))

            # Add brightened version for highlights
            bright = pygame.transform.rotate(brightened_blade, self.angle)
            bright_amount = sin(-self.angle/90 * pi / 2) * 255
            bright.set_alpha(bright_amount)
            imgs[(int(self.angle))].blit(bright, (0, 0))


        img = imgs[int(self.angle)]
        rect = rotate_on_pivot(img.get_size(), self.angle, self.pivot_pos, self.center_pos)

        render_x = rect.x - camera_offset[0]
        render_y = rect.y - camera_offset[1]    
        
        return (img, (render_x, render_y))

    def draw_hitboxes(self, surf, camera_offset=[0, 0]):
        render_x = self.x + GRASS_PROPERTIES['pivot'][0] - camera_offset[0]
        render_y = self.y + GRASS_PROPERTIES['pivot'][1] - camera_offset[1]

        pygame.draw.circle(surf, 'yellow', (render_x, render_y), 4)
        # pygame.draw.rect(surf, 'red', (render_x, render_y, img.get_width(), img.get_height()), 2)

    def update(self, t, wind_force):
        ripple = sin(t + self.timing_offset + self.angle_at_rest) * wind_force
        self.angle = ripple + self.angle_at_rest

# Purpose: Rotate an image centered to a pivot point
# Specification: This functions rottates an image, calculates the offset of the pivot point, and returns the rotated image and the corrected rect for rendering.
# Returns: Rotated image and corrected rect for rendering
def rotate_on_pivot(image_size: tuple,angle: float, pivot_pos: vec2|tuple, center_pos: vec2|tuple):
    center_offset = pivot_pos + (center_pos - pivot_pos).rotate(-angle)
    rect = pygame.Rect(center_offset.x - image_size[0]/2, center_offset.y - image_size[1]/2, image_size[0], image_size[1])

    return rect

def add_color(surf, old_color, new_color):
    final_color = [min(255, max(0, old_color[i] + new_color[i])) for i in range(3)]
    
    for x in range(surf.get_width()):
        for y in range(surf.get_height()):
            if surf.get_at((x, y)) == old_color:
                surf.set_at((x, y), final_color)

def CreateGrass(width, height, grid_size):
    return [Blade(i * grid_size, j * grid_size) for j in range(height // grid_size) for i in range(width // grid_size)]

def HandleGrass(grass, wind_force, t):
    screen.blits([blade.get_draw_offset(rotated_blades) for blade in grass])
    [blade.update(t, wind_force) for blade in grass]

# ----------------------------------------------------------------------------------------
# User Event & Timers
FPS_TIMER = pygame.USEREVENT + 1
WIND_FORCE_TIMER = pygame.USEREVENT + 2

# Pygame Display Settings
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.time.set_timer(FPS_TIMER, 250)
isRunning = True

# Noise
noise = PerlinNoise(octaves=4, seed=42)

# Grass Generation
grass = CreateGrass(WIDTH, HEIGHT, 16)
# grass = [Blade(WIDTH /2 - GRASS_PROPERTIES['pivot'][0], HEIGHT / 2 - GRASS_PROPERTIES['pivot'][1])]

blade = pygame.image.load("grass.png").convert_alpha()
blade = pygame.transform.scale(blade, GRASS_PROPERTIES['size'])
rotated_blades = {
    0: blade,
}

# Shade Blades
shaded_blade = blade.copy()
add_color(shaded_blade, (63, 155, 11), (-40, -40, -10))

# Brighten Blades
brightened_blade = blade.copy()
add_color(brightened_blade, (63, 155, 11), (40, 40, 40))

# Wind Settings
iTime = 0       # Time to use for grass sway motion
wind_force = 30 # Magnitude of wind force at given setting
pygame.time.set_timer(WIND_FORCE_TIMER, 2000)

# Debugging
print(len(grass), "blades of grass generated.")

while isRunning:
    dt = clock.tick(1000) / 1000

    # Handle Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            isRunning = False
            
        if event.type == WIND_FORCE_TIMER:
            wind_force += random.uniform(-2, 2)
            print(f"Wind Force Updated: {wind_force:.2f}")

        if event.type == FPS_TIMER:
            pygame.display.set_caption(f"2D Grass Simulation | FPS: {int(clock.get_fps())}")

    # Update Screen
    # RED GREEN BLUE
    screen.fill("#045162")

    # Grass
    # screen.blit(shaded_blade, (WIDTH / 2 - GRASS_PROPERTIES['pivot'][0], HEIGHT / 2 - GRASS_PROPERTIES['pivot'][1]))
    HandleGrass(grass, wind_force, iTime)

    iTime += 2 * dt
    pygame.display.flip()