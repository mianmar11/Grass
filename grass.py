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
        self.ori_pos = (x - GRASS_PROPERTIES['pivot'][0], y - GRASS_PROPERTIES['pivot'][1])
        self.x, self.y = self.ori_pos
        self.rect = pygame.Rect(self.x, self.y, GRASS_PROPERTIES['size'][0], GRASS_PROPERTIES['size'][1])

        self.pivot_pos = vec2(x, y)
        self.center_pos = vec2(
            self.x + GRASS_PROPERTIES['size'][0]/2,
            self.y + GRASS_PROPERTIES['size'][1]/2
        )

        # Motion
        self.timing_offset = noise([self.x / WIDTH, self.y / HEIGHT]) * 2 * pi
        self.angle = sin(0 + self.timing_offset) # Default angle of the blade (may use as unqiue id for caching)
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
        render_x = self.pivot_pos.x - camera_offset[0]
        render_y = self.pivot_pos.y - camera_offset[1]

        pygame.draw.circle(surf, 'yellow', (render_x, render_y), 4)
        # pygame.draw.rect(surf, 'red', (render_x, render_y, img.get_width(), img.get_height()), 2)

    def set_angle(self, angle):
        self.angle = angle

    def update(self, t, wind_force):
        ripple = sin(t + self.timing_offset + self.angle_at_rest) * wind_force
        self.angle = ripple + self.angle_at_rest

# Member Functions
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

# Public Functions
def CountGrassBlades(grass):
    count = 0
    for blade in grass:
        count += 1
    return count

def CreateGrass(width, height, grid_size):
    grass_blades = {}
    cached_blades_counter = {}

    for j in range(0, height, grid_size):
        for i in range(0, width, grid_size):
            blade = Blade(i + grid_size//2, j + grid_size//2)
            pos_key = f"{blade.pivot_pos.x}_{blade.pivot_pos.y}"
            grass_blades[pos_key] = blade

            angle_key = f"{blade.angle:.2f}"
            # # Cache the blades with same angle to reduce redundant calculations
            # if angle_key not in grass_blades:
            #     grass_blades[angle_key] = [blade]
            # else:
            #     grass_blades[angle_key].append(blade)
            # Count the number of blades with the same angle for debugging
            if angle_key not in cached_blades_counter:
                cached_blades_counter[angle_key] = 1
            else:
                cached_blades_counter[angle_key] += 1

    print("Cached Grass Blade Angles:")
    for angle, count in cached_blades_counter.items():
        print(f"{angle}: {count}")

    return grass_blades

def HandleGrass(draw_surf, grass, wind_force, t):
    draw_surf.blits([grass[key].get_draw_offset(ROTATED_BLADES) for key in grass.keys()])
    # [grass[key].draw_hitboxes(draw_surf) for key in grass]
    [grass[key].update(t, wind_force) for key in grass]

# Generates a simple grass image and saves it as a .png file
def GenerateGrassImg(width, height, color=(63, 155, 11), save_path="grass.png"):
    image = pygame.Surface((width, height), pygame.SRCALPHA)
    pygame.draw.polygon(image, color, [(0, height), (width/2, 0), (width, height)])

    pygame.image.save(image, save_path)


# Generate Grass Image
# GenerateGrassImg(GRASS_PROPERTIES['size'][0], GRASS_PROPERTIES['size'][1], GRASS_PROPERTIES['color'], "grass.png")

# Set Up Necessary Global Grass Assets
BLADE = pygame.image.load("grass.png").convert_alpha()
BLADE = pygame.transform.scale(BLADE, GRASS_PROPERTIES['size'])
ROTATED_BLADES = {
    0: BLADE,
}

# Shade Blades
SHADED_BLADES = BLADE.copy()
add_color(SHADED_BLADES, GRASS_PROPERTIES['color'], (-40, -40, -10))

# Brighten Blades
HIGHLIGHTENED_BLADES = BLADE.copy()
add_color(HIGHLIGHTENED_BLADES, GRASS_PROPERTIES['color'], (40, 40, 40))
