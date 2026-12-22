'''
Zaw Ye Yaint Naing

Simple 2D Interactive Grass Simulation (v0.1.0)

Purpose: The purpose of this program is to demonstrate Simple Interactive 2D grass.

Specification: This program can creates a field of grass blades that sways in the wind
and can be pushed or interacted by a dummy object (mouse in this case).

Technical Specification:
    When the grass blades are generated, they are grouped into chunks for performance 
    optimization. Each chunk contains a certain number of grass blades, and only the 
    chunks that are near the camera's view are drawn and updated. 
    Duuring the runtime, the grass blades are rotated by the wind's sway motion 
    and each rotated blades are being called from `ROTATED_BLADES` dictionary.
    If a requested blade is not presenet in the dictionary, it copies the original blade,
    rotates it, then shades it black based on the rotation angle, and then adds 
    brightness (or glow) based on the rotation angle. The final version of this rotated 
    blade is then stored in the `ROTATED_BLADES` dictionary for future use. This allows
    redudant rotated blades to be reused instead of being recalculated. 
    The push force is also applied to the center position of the grass blade instead
    of the pivot or anchor point. This can be adjusted in the future in the `ApplyForce` 
    function.

Cautions:
    This program is still in development and may contain bugs or performance issues.
    There may be visual unsettlement with grass chunks when the grass blades are rotated 
    on a bigger scale, such as grass blades being cut out due to their chunks not being 
    within the camera's view. This can be fixed by adding more offsets to the `NEIGHBOR_CHUNK_OFFSETS` list in `CONSTANTS.py`.

Credits: DaFluffyPotato(YT), Challacade(YT), jeffreythompson.org, Big Whoop Games(YT),
Skeffles(YT)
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
grass = CreateGrass(128, 128, grass_gap_size)

# Camera Settings
camera_offset = [0, 0]
isCameraActive = False
chunk_pos = [(camera_offset[0] + WIDTH/2) // CHUNK_SIZE * CHUNK_SIZE, (camera_offset[1] + HEIGHT/2) // CHUNK_SIZE * CHUNK_SIZE]

# Wind Settings
iTime = 0           # Time to use for grass sway motion
WIND_SPEED = 2      # Speed of wind force change
WIND_FORCE = 20     # Magnitude of wind force at given setting
GLOBAL_ANGLE = 0    # Angle of wind direction

# Interactive Object (Dummy) Settings
obj_pos = [WIDTH/2, HEIGHT/2]
radius = 24

# Debugging
isDebugging = True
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
                DisplayDebugInfo(grass, WIND_FORCE, chunk_pos, GLOBAL_ANGLE, iTime, total_blades)
                print("-" * 50)

        if event.type == FPS_TIMER:
            pygame.display.set_caption(f"2D Grass Simulation | FPS: {int(clock.get_fps())}")

    # Update Global Angle for Wind Direction
    GLOBAL_ANGLE = sin(iTime)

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
    # if isDebugging:
    #     DisplayNearbyGrassChunks(screen, grass, obj_pos, camera_offset)
    #     DisplayNearbyBladesCollisions(screen, grass, obj_pos, camera_offset)

    ApplyForce(grass, obj_pos, radius)  # Apply push force to the grass blades
    RelaxBlades(dt)                     # Update grass blades' based push force
    HandleGrass(screen, grass, WIND_FORCE, iTime * WIND_SPEED, camera_offset, chunk_pos) # Draw and Update Grass Blades
    
    # Draw Mouse Collision Circle
    pygame.draw.circle(screen, "#DADADA", (mpos[0], mpos[1]), radius - 5, 3 if not isCameraActive else 0)

    iTime += 1 * dt
    pygame.display.flip()