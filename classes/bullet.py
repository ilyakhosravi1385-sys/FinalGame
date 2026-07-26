import pygame

class Bullet(pygame.sprite.Sprite):

    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((20, 6))
        self.image.fill("red")

        self.rect = self.image.get_rect(center=(x, y))

        self.speed = 10

        self.mask = pygame.mask.from_surface(self.image)

    def update(self):

        self.rect.x += self.speed

        if self.rect.left > 800:
            self.kill()