# This program generates Grass asset and saves as .png

import pygame, random

def GenerateGrassImg(width, height, color=(63, 155, 11), save_path="grass.png"):
    image = pygame.Surface((width, height), pygame.SRCALPHA)
    pygame.draw.polygon(image, color, [(0, height), (width, 0), (width - random.randint(2, 3), height-random.randint(2, 3)), (random.randint(2, 3), height-random.randint(2, 3))])

    pygame.image.save(image, save_path)

pygame.init()
GenerateGrassImg(16, 32, color=random.choice([(63, 155, 11), (50, 140, 10), (70, 160, 12)]), save_path="grass.png")