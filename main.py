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


# Pygame Display Settings
pygame.init()
pygame.display.set_caption("2D Grass Simulation")

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.time.set_timer(FPS_TIMER, 100)

isRunning = True


# Grass Generation
from grass import *
grass = CreateGrass(WIDTH, HEIGHT, 32)


# Wind Settings
iTime = 0       # Time to use for grass sway motion
wind_force = 30 # Magnitude of wind force at given setting
pygame.time.set_timer(WIND_FORCE_TIMER, 2000)


# Debugging
print(len(grass), "blades of grass generated.")


# Main Loop
while isRunning:
    dt = clock.tick(0) / 1000

    # Handle Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            isRunning = False
            
        if event.type == WIND_FORCE_TIMER:
            # wind_force += random.uniform(-2, 2)
            # print(f"Wind Force Updated: {wind_force:.2f}")
            print(f"Wind Force: {wind_force:.2f} | Time: {iTime:.2f} | Grass Blades: {CountGrassBlades(grass)} | Cached Rotated Blades: {len(ROTATED_BLADES)}")

        if event.type == FPS_TIMER:
            pygame.display.set_caption(f"2D Grass Simulation | FPS: {int(clock.get_fps())}")

    # Update Screen
    # RED GREEN BLUE
    screen.fill("#045162")

    for x in range(0, WIDTH, CHUNK_SIZE):
        pygame.draw.line(screen, "#0A7D9C", (x, 0), (x, HEIGHT), 1)

    for y in range(0, HEIGHT, CHUNK_SIZE):
        pygame.draw.line(screen, "#0A7D9C", (0, y), (WIDTH, y), 1)

    # Grass
    HandleGrass(screen, grass, wind_force, iTime)

    iTime += 1 * dt
    pygame.display.flip()