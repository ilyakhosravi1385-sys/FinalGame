import pygame

class Player(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("images/player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image,(120,120))

        self.rect = self.image.get_rect(center=(100,300))

        self.speed = 5

        self.mask = pygame.mask.from_surface(self.image)

    def update(self):

        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed

        if keys[pygame.K_DOWN] and self.rect.bottom < 600:
            self.rect.y += self.speed

        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT] and self.rect.right < 800:
            self.rect.x += self.speed