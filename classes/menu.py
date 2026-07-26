import pygame
import sys

class Menu:

    def __init__(self, game):

        self.game = game

        self.bg = pygame.image.load("images/menu.png")
        self.bg = pygame.transform.scale(self.bg, (800,600))

    def create_button(self, text, x, y, w, h):

        rect = pygame.Rect(x, y, w, h)

        pygame.draw.rect(self.game.screen, "white", rect, 4, 20)

        label = self.game.font_medium.render(text, True, "white")

        self.game.screen.blit(label, label.get_rect(center=rect.center))

        return rect

    def show(self):

        while True:

            self.game.screen.blit(self.bg, (0,0))
            self.game.screen.blit(self.game.text_logo,(300,550))

            play_btn = self.create_button("Play",275,220,250,70)
            exit_btn = self.create_button("Exit",275,320,250,70)

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if play_btn.collidepoint(event.pos):
                        return

                    if exit_btn.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

            pygame.display.update()
            self.game.clock.tick(60)