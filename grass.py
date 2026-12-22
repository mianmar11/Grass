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
        self.is_colliding = False

        # Positions
        self.ori_pos = (x - GRASS_PROPERTIES['pivot'][0], y - GRASS_PROPERTIES['pivot'][1]) # topleft corner of the blade image
        self.x, self.y = self.ori_pos

        self.pivot_pos = vec2(x, y)
        self.center_pos = vec2(
            self.x + GRASS_PROPERTIES['size'][0]/2,
            self.y + GRASS_PROPERTIES['size'][1]/2
        )

        # Motion
        self.timing_offset = noise([self.x / WIDTH, self.y / HEIGHT]) * 2 * pi
        self.angle = sin(0 + self.timing_offset) # Default angle of the blade (may use as unqiue id for caching)
        self.angle_at_rest = 0

    def get_center_pos(self) -> pygame.math.Vector2:
        return self.center_pos

    def get_draw_offset(self, imgs, camera_offset=[0, 0]) -> tuple[pygame.Surface, tuple[int, int]]:
        angle_key = round(self.angle)

        if angle_key not in imgs:
            # Add new rotated image if it doesn't exist yet
            imgs[(angle_key)] = pygame.transform.rotate(BLADE, self.angle)

            # Add shade based on the rotation angle
            shade = pygame.transform.rotate(SHADED_BLADES, self.angle)
            shade_amount = sin(self.angle/90 * pi / 2) * 255
            shade.set_alpha(shade_amount)
            imgs[(angle_key)].blit(shade, (0, 0))

            # Add brightened version for highlights
            bright = pygame.transform.rotate(HIGHLIGHTENED_BLADES, self.angle)
            bright_amount = sin(-self.angle/90 * pi / 2) * 255
            bright.set_alpha(bright_amount)
            imgs[(angle_key)].blit(bright, (0, 0))


        img = imgs[angle_key]
        rect = rotate_on_pivot(img.get_size(), self.angle, self.pivot_pos, self.center_pos)

        render_x = rect.x - camera_offset[0]
        render_y = rect.y - camera_offset[1]    
        
        return (img, (render_x, render_y))

    def get_pivot_pos(self) -> pygame.math.Vector2:
        return self.pivot_pos

    def draw_hitboxes(self, surf, camera_offset=[0, 0]) -> None:
        render_x = self.pivot_pos.x - camera_offset[0]
        render_y = self.pivot_pos.y - camera_offset[1]

        pygame.draw.circle(surf, 'yellow', (render_x, render_y), 4)
        # pygame.draw.rect(surf, 'red', (render_x, render_y, img.get_width(), img.get_height()), 2)

    def set_angle(self, angle):
        self.angle = angle

    def update(self, t, wind_force):
        sway = sin(t + self.timing_offset) * wind_force
        sway *= 1 - min(1, abs(self.angle_at_rest) / MAX_PUSH) # Damp the angle if the blade has been pushed by a force
        self.angle = max(-MAX_ANGLE, min(MAX_ANGLE, sway + self.angle_at_rest)) # Clamp the angle to the maximum angle
        self.angle = sway + self.angle_at_rest


# Member Functions
def rotate_on_pivot(image_size: tuple,angle: float, pivot_pos: vec2|tuple, center_pos: vec2|tuple):
    center_offset = pivot_pos + (center_pos - pivot_pos).rotate(-angle)
    rect = pygame.Rect(center_offset.x - image_size[0]/2, center_offset.y - image_size[1]/2, image_size[0], image_size[1])

    return rect

def add_color(surf, new_color):
    for x in range(surf.get_width()):
        for y in range(surf.get_height()):

            pixel_color = surf.get_at((x, y))
            if pixel_color.a != 0:  # Only modify non-transparent pixels
                final_color = (
                    max(0, min(255, pixel_color.r + new_color[0])),
                    max(0, min(255, pixel_color.g + new_color[1])),
                    max(0, min(255, pixel_color.b + new_color[2])),
                    pixel_color.a  # Preserve the original alpha value
                )
                surf.set_at((x, y), final_color)  # Preserve the original alpha value


# Public Functions
def CountGrassBlades(grass):
    count = 0
    for blade in grass:
        count += 1
    return count

def CreateGrass(width, height, gap_size):
    grass_blades = {}
    cached_blades_counter = {}

    for j in range(0, height):
        for i in range(0, width):
            random_offset_x = random.uniform(-gap_size/4, gap_size/4)
            random_offset_y = random.uniform(-gap_size/4, gap_size/4)
            blade_pos = (i * gap_size + gap_size//2 + random_offset_x, j * gap_size + gap_size//2 + random_offset_y)

            chunk_offset = (i * gap_size // CHUNK_SIZE * CHUNK_SIZE, j * gap_size // CHUNK_SIZE * CHUNK_SIZE) # Round the x and y position to the nearest chunk size for caching
            if grass_blades.get(chunk_offset) == None:
                grass_blades[chunk_offset] = {}

            blade = Blade(*blade_pos)
            pos_key = (blade.center_pos.x // gap_size, blade.center_pos.y // gap_size) # Round the y position to the nearest gap size for caching
            grass_blades[chunk_offset][pos_key] = blade

    return grass_blades

def DisplayNearbyBladesCollisions(draw_surf, grass, obj_pos, camera_offset):
    for offset in [(-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]:
        chunk_offset = (int(obj_pos[0] // CHUNK_SIZE * CHUNK_SIZE + offset[0] * CHUNK_SIZE), int(obj_pos[1] // CHUNK_SIZE * CHUNK_SIZE + offset[1] * CHUNK_SIZE))

        if chunk_offset not in grass:
            continue

        for key in grass[chunk_offset].keys():
            blade = grass[chunk_offset][key]
            blade_pivot_pos = blade.get_pivot_pos()
            pygame.draw.circle(draw_surf, "#DADADA", (blade_pivot_pos[0] - camera_offset[0], blade_pivot_pos[1] - camera_offset[1]), GRASS_PROPERTIES['collision_radius'], 2)

def DisplayNearbyGrassChunks(draw_surf, grass, obj_pos, camera_offset):
    for offset in [(-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]:
        chunk_offset = (int(obj_pos[0] // CHUNK_SIZE * CHUNK_SIZE + offset[0] * CHUNK_SIZE), int(obj_pos[1] // CHUNK_SIZE * CHUNK_SIZE + offset[1] * CHUNK_SIZE))

        if chunk_offset not in grass:
            continue

        pygame.draw.rect(draw_surf, "#DADADA", (chunk_offset[0] - camera_offset[0], chunk_offset[1] - camera_offset[1], CHUNK_SIZE, CHUNK_SIZE), 2)

def HandleGrass(draw_surf, grass, wind_force, t, camera_offset=[0, 0], chunk_pos=[0, 0], obj_pos=[0, 0], obj_radius=24, max_push=30):
    for offset in NEIGHBOR_CHUNK_OFFSETS:
        chunk_offset = (chunk_pos[0] + offset[0] * CHUNK_SIZE, chunk_pos[1] + offset[1] * CHUNK_SIZE)
        
        if chunk_offset not in grass:
            continue

        # Draw Grass Blades
        draw_surf.blits([grass[chunk_offset][key].get_draw_offset(ROTATED_BLADES, camera_offset) for key in grass[chunk_offset].keys()])
        # [grass[chunk_offset][key].draw_hitboxes(draw_surf, camera_offset) for key in grass[chunk_offset].keys() if isDebugging]

        # Update Grass Blades
        [grass[chunk_offset][key].update(t, wind_force) for key in grass[chunk_offset].keys()]

    # Handle Grass Blade Collisions with Object
    # for offset in [(-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]:
    #     chunk_offset = (int(obj_pos[0] // CHUNK_SIZE * CHUNK_SIZE + offset[0] * CHUNK_SIZE), int(obj_pos[1] // CHUNK_SIZE * CHUNK_SIZE + offset[1] * CHUNK_SIZE))

    #     if chunk_offset not in grass:
    #         continue

    #     for key in grass[chunk_offset].keys():
    #         blade = grass[chunk_offset][key]

    #         blade_pivot_pos = blade.get_pivot_pos()
    #         distance = vec2(blade_pivot_pos).distance_to(vec2(obj_pos))

    #         # Check Collision
    #         if distance < (obj_radius + GRASS_PROPERTIES['collision_radius']):
    #             print(f"Collision Detected: Blade at {blade_pivot_pos} with Object at {obj_pos} | Distance: {distance:.2f}")
    #             # Calculate the angle of the blade based on the object's position
    #             direction = vec2(blade_pivot_pos) - vec2(obj_pos)
    #             push = -(direction.x / distance) * (1 - distance / obj_radius) * max_push
    #             if abs(push) > abs(blade.angle_at_rest):   # strongest push wins
    #                 blade.angle_at_rest = push


# Generates a simple grass image and saves it as a .png file
def GenerateGrassImg(width, height, color=(63, 155, 11), save_path="grass.png"):
    image = pygame.Surface((width, height), pygame.SRCALPHA)

    # Triangle Shape of Grass Blade
    # pygame.draw.polygon(image, color, [(0, height), (width/2, 0), (width, height)], 3)

    # Add gradient shading to the grass blade
    for y in range(height):
        shade_factor = y / height
        shade_color = (
            max(0, min(255, int(color[0] * (1 - shade_factor)))),
            max(0, min(255, int(color[1] * (1 - shade_factor)))),
            max(0, min(255, int(color[2] * (1 - shade_factor))))
        )
        pygame.draw.line(image, shade_color, (0, y), (width, y))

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
add_color(SHADED_BLADES, (-80, -80, -80))

# Brighten Blades
HIGHLIGHTENED_BLADES = BLADE.copy()
add_color(HIGHLIGHTENED_BLADES, (40, 40, 40))
