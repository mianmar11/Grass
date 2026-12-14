'''
This program generates Grass asset and saves as .png
'''

import pygame, random

class Grass:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, (255, 255, 255), [(0, self.height), (self.width, 0), (self.width - random.randint(2, 3), self.height-2)])
        self.pivot = (self.width/2, self.height)
        self.rot_angle = 0

        pygame.image.save(self.image, "grass.png")

    def from_image(self, image_path, gtype):
        self.image = pygame.image.load(image_path, "grass.png")
        self.type = gtype

        pygame.image.save(self.image, "grass1.png")

# Generates and Save grass asset as .png
pygame.init()
grass = Grass(8, 16)