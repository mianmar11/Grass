'''
Zaw Ye Yaint Naing

Purpose: The purpose of this program is to demonstrate Simple 2D grass.

Specification: This program create a simple grass visual 
that can interact with given object that can eiither be mouse, or an game object.

Credits: DaFluffyPotato, Challacade, jeffreythompson.org
'''
import pygame
from CONSTANTS import *


# Pygame Display Settings
pygame.init()
pygame.display.set_caption("2D Grass Simulation")

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

isRunning = True


# User Event & Timers
FPS_TIMER = pygame.USEREVENT + 1
WIND_FORCE_TIMER = pygame.USEREVENT + 2
DEBUG_TIMER = pygame.USEREVENT + 3
pygame.time.set_timer(FPS_TIMER, 100)
pygame.time.set_timer(WIND_FORCE_TIMER, 2000)
pygame.time.set_timer(DEBUG_TIMER, 1000)


# Grass Generation
from grass import *
grass_gap_size = 16
grass = CreateGrass(32, 32, grass_gap_size)

camera_offset = [0, 0]
isCameraActive = False
chunk_pos = [(camera_offset[0] + WIDTH/2) // CHUNK_SIZE * CHUNK_SIZE, (camera_offset[1] + HEIGHT/2) // CHUNK_SIZE * CHUNK_SIZE]


# Wind Settings
iTime = 0           # Time to use for grass sway motion
wind_force = 20     # Magnitude of wind force at given setting
global_angle = 0    # Angle of wind direction


# Interactive Object Settings
obj_pos = [WIDTH/2, HEIGHT/2]
radius = 24

# Debugging
isDebugging = False
total_chunks = CountGrassBlades(grass)
total_blades = sum([len(grass[chunk]) for chunk in grass.keys()])


# Functions
def DisplayDebugInfo(grass, wind_force, chunk_pos, global_angle, iTime, total_blades):
    print(f"Wind Force: {wind_force:.2f} | Wind Angle: {global_angle:.2f} | Time: {iTime:.2f}")
    
    active_grass_blades = 0
    active_chunks = 0
    for offset in NEIGHBOR_CHUNK_OFFSETS:
        chunk_offsets = (int(chunk_pos[0] + offset[0] * CHUNK_SIZE), int(chunk_pos[1] + offset[1] * CHUNK_SIZE))
        
        try:
            active_grass_blades += len(grass[chunk_offsets])
            active_chunks += 1
        except KeyError:
            pass

    print(f"Total Chunks: {len(grass)} | Total Grass Blades: {total_blades}")
    print(f"Active Chunks: {active_chunks} | Active Grass Blades: {active_grass_blades}")

def DisplayGrassBladeCount(total_chunks, total_blades):
    print(f"Chunks: {total_chunks} | Grass Blades: {total_blades}")

def DrawChunkGrid(surf, camera_offset):
    for chunk_x in range(-CHUNK_SIZE, WIDTH + CHUNK_SIZE, CHUNK_SIZE):
        for chunk_y in range(-CHUNK_SIZE, HEIGHT + CHUNK_SIZE, CHUNK_SIZE):
            pygame.draw.rect(surf, "#0A7E8C", (chunk_x - camera_offset[0] % CHUNK_SIZE, chunk_y - camera_offset[1] % CHUNK_SIZE, CHUNK_SIZE, CHUNK_SIZE), 1)
            # Middle Chunk
            if chunk_x == WIDTH//2 and chunk_y == HEIGHT//2:
                pygame.draw.rect(surf, "#FFE600", (chunk_x - camera_offset[0] % CHUNK_SIZE, chunk_y - camera_offset[1] % CHUNK_SIZE, CHUNK_SIZE, CHUNK_SIZE), 3)

def UpdateCamera(camera_offset, mpos, dt):
    if mpos[0] < 100:
        camera_offset[0] -= 100 * dt * 2
    elif mpos[0] > WIDTH - 100:
        camera_offset[0] += 100 * dt * 2

    if mpos[1] < 100:
        camera_offset[1] -= 100 * dt * 2
    elif mpos[1] > HEIGHT - 100:
        camera_offset[1] += 100 * dt * 2


# Main Loop
while isRunning:
    dt = clock.tick(0) / 1000
    mpos = pygame.mouse.get_pos()

    # Handle Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            isRunning = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:  # Right Mouse Button
                isCameraActive = not isCameraActive

        if event.type == WIND_FORCE_TIMER:
            # wind_force += random.uniform(-2, 2)
            pass
        
        if event.type == DEBUG_TIMER:
            if isDebugging:
                DisplayDebugInfo(grass, wind_force, chunk_pos, global_angle, iTime, total_blades)
                print("-" * 50)

        if event.type == FPS_TIMER:
            pygame.display.set_caption(f"2D Grass Simulation | FPS: {int(clock.get_fps())}")

    # Update Global Angle for Wind Direction
    global_angle = sin(iTime)

    # Update Camera & Chhnk Offset
    if isCameraActive:
        UpdateCamera(camera_offset, mpos, dt)
        chunk_pos = [(camera_offset[0] + WIDTH/2) // CHUNK_SIZE * CHUNK_SIZE, (camera_offset[1] + HEIGHT/2) // CHUNK_SIZE * CHUNK_SIZE]

    # Update Object Position
    obj_pos = [mpos[0] + camera_offset[0], mpos[1] + camera_offset[1]]

    # Update Screen
    screen.fill("#045162")

    # Draw Chunked Grid
    DrawChunkGrid(screen, camera_offset)

    # Grass
    if isDebugging:
        DisplayNearbyGrassChunks(screen, grass, obj_pos, camera_offset)
    
    HandleGrass(screen, grass, wind_force, iTime, camera_offset, chunk_pos, obj_pos, radius)
    
    if isDebugging:
        DisplayNearbyBladesCollisions(screen, grass, obj_pos, camera_offset)

    # Draw Mouse Collision Circle
    pygame.draw.circle(screen, "#DADADA", (mpos[0], mpos[1]), radius, 3 if not isCameraActive else 0)

    iTime += 2 * dt
    pygame.display.flip()