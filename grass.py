# Grass Imeplmentation 

from CONSTANTS import *
import pygame, random
from pygame.math import Vector2 as vec2
from perlin_noise import PerlinNoise
from math import *

noise = PerlinNoise(octaves=4, seed=42)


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
            imgs[(int(self.angle))] = pygame.transform.rotate(BLADE, self.angle)

            # Add shade based on the rotation angle
            shade = pygame.transform.rotate(SHADED_BLADES, self.angle)
            shade_amount = sin(self.angle/90 * pi / 2) * 255
            shade.set_alpha(shade_amount)
            imgs[(int(self.angle))].blit(shade, (0, 0))

            # Add brightened version for highlights
            bright = pygame.transform.rotate(HIGHLIGHTENED_BLADES, self.angle)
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


def CountGrassBlades(grass):
    count = 0
    for blade in grass:
        count += 1
    return count

def HandleGrass(draw_surf, grass, wind_force, t):
    draw_surf.blits([blade.get_draw_offset(ROTATED_BLADES) for blade in grass])
    [blade.update(t, wind_force) for blade in grass]

# Generates a simple grass image and saves it as a .png file
def GenerateGrassImg(width, height, color=(63, 155, 11), save_path="grass.png"):
    image = pygame.Surface((width, height), pygame.SRCALPHA)
    pygame.draw.polygon(image, color, [(0, height), (width, 0), (width - random.randint(2, 3), height-random.randint(2, 3)), (random.randint(2, 3), height-random.randint(2, 3))])

    pygame.image.save(image, save_path)


# Set Up Necessary Global Grass Assets
BLADE = pygame.image.load("grass.png").convert_alpha()
BLADE = pygame.transform.scale(BLADE, GRASS_PROPERTIES['size'])
ROTATED_BLADES = {
    0: BLADE,
}

# Shade Blades
SHADED_BLADES = BLADE.copy()
add_color(SHADED_BLADES, (63, 155, 11), (-40, -40, -10))

# Brighten Blades
HIGHLIGHTENED_BLADES = BLADE.copy()
add_color(HIGHLIGHTENED_BLADES, (63, 155, 11), (40, 40, 40))
