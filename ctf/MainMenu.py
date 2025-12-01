import pygame
import sys
import maps
from pygame.locals import *
from button import Button
import images

screen_width = 1000
screen_height = 600


# Initialize Pygame
class MainMenu:
    def __init__(self):
        # self.screen = screen
        pygame.display.set_caption("Game Menu")

        self.current_map = maps.map0
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        self.start_game = False
        self.running = True
        self.players = 1

        self.buttons = []

        self.selector1_x = 500
        self.selector1_y = 450
        self.selector2_x = 500
        self.selector2_y = 250

        self.BLACK = (0, 0, 0)
        self.LIGHT_GRAY = (170, 170, 170)
        self.DARK_GRAY = (100, 100, 100)
        self.NEON_GREEN = (57, 255, 20)
        
        game_font = "./data/game_font/Super_Comic.ttf"
        font = pygame.font.Font(game_font, 25)
        titlefont = pygame.font.Font(game_font, 40)
        smallfont = pygame.font.Font(game_font, 10)
        self.play_text = font.render("Play", True, self.BLACK)
        self.quit_text = font.render("Quit", True, self.BLACK)
        self.title_text = titlefont.render(
            "Capture The Flag", True, self.BLACK
        )
        self.map_text = font.render("Map Selector", True, self.BLACK)
        self.map1_text = smallfont.render("Map1", True, self.BLACK)
        self.map2_text = smallfont.render("Map2", True, self.BLACK)
        self.map3_text = smallfont.render("Map3", True, self.BLACK)

        self.gamemode_text = font.render("Mode Selector", True, self.BLACK)
        self.solo_text = smallfont.render("SOLO", True, self.BLACK)
        self.duo_text = smallfont.render("DUO", True, self.BLACK)

    # Colors

    def get_map(self):
        return self.current_map

    def get_players(self):
        return self.players

    def draw_text(self):
        self.screen.blit(self.play_text, (320, 160))
        self.screen.blit(self.map_text, (520, 160))
        self.screen.blit(self.quit_text, (320, 260))
        self.screen.blit(self.title_text, (320, 100))
        self.screen.blit(self.gamemode_text, (520, 360))
        self.screen.blit(self.map1_text, (500, 260))
        self.screen.blit(self.map2_text, (575, 260))
        self.screen.blit(self.map3_text, (650, 260))
        self.screen.blit(self.solo_text, (500, 460))
        self.screen.blit(self.duo_text, (575, 460))

    def run_screen(self):
        while self.running:
            self.screen.fill((60, 25, 60))

            for x in range(screen_width):
                for y in range(screen_height):
                    if (
                        x % (images.TILE_SIZE) == 0
                        and y % (images.TILE_SIZE) == 0
                    ):
                        self.screen.blit(images.desert, (x, y))

            mouse = pygame.mouse.get_pos()

            for i in range(2):
                button = Button(260, 150 + (i * 100), 200, 50)
                self.buttons.append(button)

            for i in range(3):
                button = Button(500 + (i * 75), 250, 50, 50)
                self.buttons.append(button)

            for i in range(2):
                button = Button(500 + (i * 75), 450, 50, 50)
                self.buttons.append(button)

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

            pygame.draw.rect(
                self.screen,
                self.NEON_GREEN,
                [self.selector1_x, self.selector1_y, 50, 5],
            )
            pygame.draw.rect(
                self.screen,
                self.NEON_GREEN,
                [self.selector2_x, self.selector2_y, 50, 5],
            )

            self.draw_text()

            # Event handling
            for event in pygame.event.get():
                if event.type == QUIT or (
                    event.type == KEYDOWN and event.key == K_ESCAPE
                ):
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 260 <= mouse[0] <= 460 and 150 <= mouse[1] <= 200:
                        # self.running = False
                        return True
                    if 260 <= mouse[0] <= 460 and 250 <= mouse[1] <= 300:
                        pygame.quit()
                        sys.exit()
                    if 500 <= mouse[0] <= 550 and 250 <= mouse[1] <= 300:
                        self.current_map = maps.map0
                        self.selector2_x = 500
                    if 575 <= mouse[0] <= 625 and 250 <= mouse[1] <= 300:
                        self.current_map = maps.map1
                        self.selector2_x = 575
                    if 650 <= mouse[0] <= 700 and 250 <= mouse[1] <= 300:
                        self.current_map = maps.map2
                        self.selector2_x = 650
                    if 500 <= mouse[0] <= 550 and 450 <= mouse[1] <= 500:
                        self.players = 1
                        self.selector1_x = 500
                    if 575 <= mouse[0] <= 625 and 450 <= mouse[1] <= 500:
                        self.players = 2
                        self.selector1_x = 575

            pygame.display.flip()
