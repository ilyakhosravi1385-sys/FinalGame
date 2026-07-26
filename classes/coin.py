import pygame
import random

class Coin(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("images/coin.png")
        self.image = pygame.transform.scale(self.image, (40, 40))

        x = random.randint(50, 750)
        y = random.randint(50, 550)

        self.rect = self.image.get_rect(center=(x, y))

        self.mask = pygame.mask.from_surface(self.image)