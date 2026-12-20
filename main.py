'''
Zaw Ye Yaint Naing

Purpose: The purpose of this program is to demonstrate Simple 2D grass.

Specification: This program create a simple grass visual 
that can interact with given object that can eiither be mouse, or an game object.

Technical Specification:
'''
import pygame
from CONSTANTS import *


# User Event & Timers
FPS_TIMER = pygame.USEREVENT + 1
WIND_FORCE_TIMER = pygame.USEREVENT + 2
CACHE_TIMER = pygame.USEREVENT + 3


# Pygame Display Settings
pygame.init()
pygame.display.set_caption("2D Grass Simulation")

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.time.set_timer(FPS_TIMER, 100)

isRunning = True

camera_offset = [0, 0]


# Grass Generation
from grass import *
grass = CreateGrass(32, 32, 16)


# Cached Images
cached_surface = dict()
pygame.time.set_timer(CACHE_TIMER, 1000)


# Wind Settings
iTime = 0           # Time to use for grass sway motion
wind_force = 20     # Magnitude of wind force at given setting
global_angle = 0    # Angle of wind direction
pygame.time.set_timer(WIND_FORCE_TIMER, 2000)


# Debugging
# for chunk in grass:
#     print(f"Chunk Key: {chunk}")
#     for blade in grass[chunk]:
#         print(f"    Blade Key: {blade} | Pivot: {grass[chunk][blade].pivot_pos}")
print(f"Chunks: {CountGrassBlades(grass)} |", end=" ")
total_blades = 0
for chunk in grass:
    total_blades += CountGrassBlades(grass[chunk])
print(f"Total Grass Blades: {total_blades}")

def GetCachedSurface(grass, ROTATED_BLADES):
    # Create a new surface to draw the cached grass blades
    cached_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    # Draw each blade of grass onto the cached surface
    for key in grass.keys():
        blade = grass[key]
        img, pos = blade.get_draw_offset(ROTATED_BLADES)
        cached_surface.blit(img, pos)

    return cached_surface

# Main Loop
while isRunning:
    dt = clock.tick(0) / 1000
    mpos = pygame.mouse.get_pos()

    # Handle Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            isRunning = False

        # Time to cache the blades into chunked images for performance optimization
        # if event.type == CACHE_TIMER:
        #     cached_surface[f"{degrees(global_angle):.2f}"] = GetCachedSurface(grass, ROTATED_BLADES)

        if event.type == WIND_FORCE_TIMER:
            # wind_force += random.uniform(-2, 2)
            print(f"Wind Force: {wind_force:.2f} | Time: {iTime:.2f} | Grass Blades: {CountGrassBlades(grass)} | Cached Rotated Blades: {len(ROTATED_BLADES)} | Cached Surfaces: {len(cached_surface)}")

        if event.type == FPS_TIMER:
            pygame.display.set_caption(f"2D Grass Simulation | FPS: {int(clock.get_fps())}")

    global_angle = sin(iTime)

    # Update Screen
    screen.fill("#045162")

    # Draw Chunked Grid
    for chunk_x in range(-CHUNK_SIZE, WIDTH + CHUNK_SIZE, CHUNK_SIZE):
        for chunk_y in range(-CHUNK_SIZE, HEIGHT + CHUNK_SIZE, CHUNK_SIZE):
            pygame.draw.rect(screen, "#0A7E8C", (chunk_x - camera_offset[0] % CHUNK_SIZE, chunk_y - camera_offset[1] % CHUNK_SIZE, CHUNK_SIZE, CHUNK_SIZE), 1)
            # Middle Chunk
            if chunk_x == WIDTH//2 and chunk_y == HEIGHT//2:
                pygame.draw.rect(screen, "#FFE600", (chunk_x - camera_offset[0] % CHUNK_SIZE, chunk_y - camera_offset[1] % CHUNK_SIZE, CHUNK_SIZE, CHUNK_SIZE), 3)

    if mpos[0] < 100:
        camera_offset[0] -= 100 * dt * 2
    elif mpos[0] > WIDTH - 100:
        camera_offset[0] += 100 * dt * 2

    if mpos[1] < 100:
        camera_offset[1] -= 100 * dt * 2
    elif mpos[1] > HEIGHT - 100:
        camera_offset[1] += 100 * dt * 2

    # Grass
    HandleGrass(screen, grass, wind_force, iTime, camera_offset, [(camera_offset[0] + WIDTH/2) // CHUNK_SIZE * CHUNK_SIZE, (camera_offset[1] + HEIGHT/2) // CHUNK_SIZE * CHUNK_SIZE])

    iTime += 2 * dt
    pygame.display.flip()