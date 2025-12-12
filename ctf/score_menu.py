import sys

import pygame
from button import Button
from pygame.locals import *
import images


class ScoreMenu:
    def __init__(self):
        self.screen = pygame.display.set_mode((1000, 600))
        self.running = True
        self.WHITE = (255, 255, 255)
        self.LIGHT_GRAY = (170, 170, 170)
        self.DARK_GRAY = (100, 100, 100)
        self.NEON_GREEN = (57, 255, 20)

        self.buttons = []

        self.tanks_list = [
            "USA_score",
            "Russia_score",
            "Germany_score",
            "Brazil_score",
            "Random_tank_1_score",
            "Random_tank_2_score",
        ]

        self.font = pygame.font.SysFont("Corbel", 35)
        self.play_text = self.font.render("Play", True, self.WHITE)
        self.quit_text = self.font.render("Quit", True, self.WHITE)
        self.score = []

    def run_screen(self, score):
        while self.running:
            self.screen.fill((60, 25, 60))
            mouse = pygame.mouse.get_pos()

            for x in range(1000 // images.TILE_SIZE + 1):
                for y in range(600 // images.TILE_SIZE + 1):
                    self.screen.blit(
                        images.desert,
                        (x * images.TILE_SIZE, y * images.TILE_SIZE),
                    )

            self.score_text = self.font.render(
                "Score: " + str(score), True, self.WHITE
            )

            for i in range(2):
                button = Button(260, 150 + (i * 100), 200, 50)
                self.buttons.append(button)

            for i in range(len(score)):
                self.score_text = self.font.render(
                    self.tanks_list[i] + ":   " + str(score[i]),
                    True,
                    self.WHITE,
                )
                self.screen.blit(self.score_text, (500, 60 + i * 100))

            for button in self.buttons:
                if button.mouse_within(mouse):
                    pygame.draw.rect(
                        self.screen,
                        self.LIGHT_GRAY,
                        [button.x, button.y, button.width, button.height],
                    )
                elif not button.mouse_within(mouse):
                    pygame.draw.rect(
                        self.screen,
                        self.DARK_GRAY,
                        [button.x, button.y, button.width, button.height],
                    )

            self.screen.blit(self.play_text, (320, 160))
            self.screen.blit(self.quit_text, (320, 260))

            for event in pygame.event.get():
                if event.type == pygame.QUIT or (
                    event.type == KEYDOWN and event.key == K_ESCAPE
                ):
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 260 <= mouse[0] <= 460 and 150 <= mouse[1] <= 200:
                        self.running = False
                        print("försöker sitt bästa")
                        return True
                    if 260 <= mouse[0] <= 460 and 250 <= mouse[1] <= 300:
                        pygame.quit()
                        sys.exit()
            pygame.display.update()
