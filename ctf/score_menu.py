import sys

import images
import pygame
from button import Button
from pygame.locals import *


class ScoreMenu:
    """ The score menu class for showing the score
    and being able to play again or quit"""
    def __init__(self):
        # Display size
        self.screen = pygame.display.set_mode((1000, 600))
        
        self.running = True
        # Defines main colors in RGB format.
        self.BLACK = (0, 0, 0)
        self.LIGHT_GRAY = (170, 170, 170)
        self.DARK_GRAY = (100, 100, 100)
        self.NEON_GREEN = (57, 255, 20)

        self.buttons = []

        self.tanks_list = [
            "USA Score",
            "Russia Score",
            "Germany Score",
            "Brazil Score",
            "Israel Score",
            "Sotuh Korea Score",
        ]

        self.font = pygame.font.SysFont("Corbel", 50)
        self.play_text = self.font.render("Play", True, self.BLACK)
        self.quit_text = self.font.render("Quit", True, self.BLACK)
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
                "Score: " + str(score), True, self.BLACK
            )

            for i in range(2):
                button = Button(260, 150 + (i * 100), 200, 50)
                self.buttons.append(button)

            for i in range(len(score)):
                self.score_text = self.font.render(
                    self.tanks_list[i] + ":   " + str(score[i]),
                    True,
                    self.BLACK,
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
