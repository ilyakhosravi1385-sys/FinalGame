import pygame
import random

class Enemy(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("images/enemy.png").convert_alpha()
        self.image = pygame.transform.flip(self.image, True, False)
        self.image = pygame.transform.scale(self.image, (70,70))

        x = random.randint(850, 1400)
        y = random.randint(50, 550)

        self.rect = self.image.get_rect(center=(x, y))

        self.speed = random.randint(3,6)

        self.mask = pygame.mask.from_surface(self.image)

    def update(self):

        self.rect.x -= self.speed

        if self.rect.right < 0:

            self.rect.x = random.randint(850,1400)
            self.rect.y = random.randint(50,550)
            self.speed = random.randint(3,6)

    def reset_position(self):

        self.rect.x = random.randint(850,1400)
        self.rect.y = random.randint(50,550)
        self.speed = random.randint(3,6)