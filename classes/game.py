import pygame
import random
import sys

from .player import Player
from .enemy import Enemy
from .bullet import Bullet
from .menu import Menu


class Game:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode((800,600))
        pygame.display.set_caption("Shooter Game")

        self.clock = pygame.time.Clock()

        self.background = pygame.image.load("images/background.png")
        self.background = pygame.transform.scale(self.background,(800,600))

        self.font_big = pygame.font.SysFont("Impact",60)
        self.font_medium = pygame.font.SysFont("Impact",35)
        self.font_small = pygame.font.SysFont("Impact",25)

        self.text_win = self.font_big.render("YOU WIN",True,"green")
        self.text_over = self.font_big.render("GAME OVER",True,"red")
        self.text_return = self.font_medium.render("Press ENTER",True,"white")

        self.text_logo = self.font_small.render("make by ILIA KHOSRAVI",True,"white")

        self.menu = Menu(self)

    def reset_game(self):

        self.player = Player()
        self.player_group = pygame.sprite.GroupSingle(self.player)

        self.enemy_group = pygame.sprite.Group()

        for _ in range(5):
            enemy = Enemy()
            self.enemy_group.add(enemy)

        self.bullet_group = pygame.sprite.Group()

        self.score = 0
        self.lives = 3

    def run(self):

        while True:

            self.menu.show()
            self.reset_game()

            playing = True
            win = False
            game_over = False

            while playing:

                self.screen.blit(self.background, (0,0))
                self.screen.blit(self.text_logo,(300,550))

                self.player_group.update()
                self.enemy_group.update()
                self.bullet_group.update()

                self.player_group.draw(self.screen)
                self.enemy_group.draw(self.screen)
                self.bullet_group.draw(self.screen)

                score_text = self.font_small.render(
                    "Score : " + str(self.score), True, "white")

                lives_text = self.font_small.render(
                    "Lives : " + str(self.lives), True, "white")

                self.screen.blit(score_text, (20,20))
                self.screen.blit(lives_text, (20,50))

                for event in pygame.event.get():

                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()

                    if event.type == pygame.MOUSEBUTTONDOWN:

                        if event.button == 1:

                            bullet = Bullet(
                                self.player.rect.right,
                                self.player.rect.centery
                            )

                            self.bullet_group.add(bullet)

                # برخورد گلوله با دشمن
                hits = pygame.sprite.groupcollide(
                    self.bullet_group,
                    self.enemy_group,
                    True,
                    False,
                    pygame.sprite.collide_mask
                )

                if hits:

                    self.score += len(hits)

                    for enemy in hits.values():
                        enemy[0].reset_position()

                # برخورد بازیکن با دشمن
                player_hits = pygame.sprite.spritecollide(
                    self.player,
                    self.enemy_group,
                    False,
                    pygame.sprite.collide_mask
                )

                if player_hits:

                    self.lives -= 1

                    for enemy in player_hits:
                        enemy.reset_position()

                # شرط برد
                if self.score >= 15:
                    playing = False
                    win = True

                # شرط باخت
                if self.lives <= 0:
                    playing = False
                    game_over = True

                pygame.display.update()
                self.clock.tick(60)

            while win:

                self.screen.fill("#093A0B")

                self.screen.blit(
                    self.text_win,
                    self.text_win.get_rect(center=(400,250))
                )

                self.screen.blit(
                    self.text_return,
                    self.text_return.get_rect(center=(400,330))
                )

                for event in pygame.event.get():

                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()

                    if event.type == pygame.KEYDOWN:

                        if event.key == pygame.K_RETURN:
                            win = False

                pygame.display.update()
                self.clock.tick(60)

            while game_over:

                self.screen.fill("darkred")

                self.screen.blit(
                    self.text_over,
                    self.text_over.get_rect(center=(400,250))
                )

                self.screen.blit(
                    self.text_return,
                    self.text_return.get_rect(center=(400,330))
                )

                for event in pygame.event.get():

                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()

                    if event.type == pygame.KEYDOWN:

                        if event.key == pygame.K_RETURN:
                            game_over = False

                pygame.display.update()
                self.clock.tick(60)