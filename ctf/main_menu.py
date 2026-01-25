import sys

import images
import maps
import pygame
from button import Button
from pygame.locals import *

screen_width = 1000
screen_height = 600


# Initialize Pygame


class MainMenu:
    def __init__(self):
        pygame.display.set_caption("Game Menu")

        self.current_map = maps.map0
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        self.start_game = False
        self.running = True
        self.players = 1

        self.buttons = []
        self.tanks_list = []
        self.background = pygame.Surface(self.screen.get_size())
        self.mini_map = pygame.Surface(self.screen.get_size())

        self.selector1_x = 575
        self.selector1_y = 460
        self.selector2_x = 575
        self.selector2_y = 240

        self.BLACK = (0, 0, 0)
        self.LIGHT_GRAY = (170, 170, 170)
        self.DARK_GRAY = (100, 100, 100)
        self.NEON_GREEN = (57, 255, 20)

        game_font = "./data/game_font/PressStart2P.ttf"
        font = pygame.font.Font(game_font, 20)
        titlefont = pygame.font.Font(game_font, 50)
        subtitlefont = pygame.font.Font(game_font, 35)
        smallfont = pygame.font.Font(game_font, 10)
        self.play_text = font.render("Play", True, self.BLACK)
        self.quit_text = font.render("Quit", True, self.BLACK)
        self.title_text = titlefont.render(
            "Capture The Flag", True, self.BLACK
        )
        self.subtitle_text = subtitlefont.render(
            "World Conquest", True, self.BLACK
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
        self.screen.blit(self.play_text, (150, 250))
        self.screen.blit(self.map_text, (480, 200))
        self.screen.blit(self.quit_text, (150, 360))
        self.screen.blit(self.title_text, (100, 50))
        self.screen.blit(self.subtitle_text, (250, 110))
        self.screen.blit(self.gamemode_text, (480, 420))
        self.screen.blit(self.map1_text, (575, 260))
        self.screen.blit(self.map2_text, (575, 320))
        self.screen.blit(self.map3_text, (575, 380))
        self.screen.blit(self.solo_text, (575, 480))
        self.screen.blit(self.duo_text, (575, 540))

    def draw_mini_maps(self):
        self.tanks_list = []
        self.bases_list = []

        mini_surface = pygame.Surface(
            (self.current_map.width * 70, self.current_map.height * 70),
            pygame.SRCALPHA,
        )

        tile_size = 70

        for x in range(self.current_map.width):
            for y in range(self.current_map.height):
                # Get the type of box
                box_type = self.current_map.boxAt(x, y)
                pos = (x * tile_size, y * tile_size)

                if box_type == 1:  # Rock box (solid)
                    mini_surface.blit(images.rockbox, pos)

                elif box_type == 2:  # Wood box (destructible)
                    mini_surface.blit(images.woodbox, pos)

                elif box_type == 3:  # Metal box (solid)
                    mini_surface.blit(images.metalbox, pos)

        for i in range(0, len(self.current_map.start_positions)):
            # Get the starting position of the tank "i"
            pos = self.current_map.start_positions[i]

            tank_x, tank_y = images.tanks[i].get_size()
            tank_x = pos[0] * tile_size - tile_size / 2
            tank_y = pos[1] * tile_size - tile_size / 2
            # Create the tank, images.tanks contains the image representing the tank
            mini_surface.blit(images.tanks[i], (tank_x, tank_y))

        flag_x = self.current_map.flag_position[0] * tile_size - tile_size / 2
        flag_y = self.current_map.flag_position[1] * tile_size - tile_size / 2

        mini_surface.blit(images.flag, (flag_x, flag_y))

        return mini_surface

    def run_screen(self):
        while self.running:
            self.screen.fill((60, 25, 60))

            # Applies desert tile texture to the background
            for x in range(screen_width // images.TILE_SIZE + 1):
                for y in range(screen_height // images.TILE_SIZE + 1):
                    self.screen.blit(
                        images.desert,
                        (x * images.TILE_SIZE, y * images.TILE_SIZE),
                    )

            mouse = pygame.mouse.get_pos()

            for i in range(2):  # PLAY/ QUIT
                button = Button(90, 240 + (i * 110), 200, 50)
                self.buttons.append(button)

            for i in range(3):  # Maps
                button = Button(575, 240 + (i * 60), 50, 50)
                self.buttons.append(button)

            for i in range(2):  # Modes
                button = Button(575, 460 + (i * 60), 50, 50)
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

            mini_map = self.draw_mini_maps()

            scale = 0.25
            w = int(mini_map.get_width() * scale)
            h = int(mini_map.get_height() * scale)
            mini_map_scaled = pygame.transform.smoothscale(mini_map, (w, h))
            self.screen.blit(mini_map_scaled, (720, 200))

            # Event handling
            for event in pygame.event.get():
                if event.type == QUIT or (
                    event.type == KEYDOWN and event.key == K_ESCAPE
                ):
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if (
                        90 <= mouse[0] <= 290 and 240 <= mouse[1] <= 290
                    ):  # PLAY
                        # self.running = False
                        return True
                    if (
                        90 <= mouse[0] <= 290 and 350 <= mouse[1] <= 400
                    ):  # QUIT
                        pygame.quit()
                        sys.exit()
                    if (
                        575 <= mouse[0] <= 625 and 240 <= mouse[1] <= 290
                    ):  # MAP 1
                        self.current_map = maps.map0
                        self.selector2_y = 240
                    if (
                        575 <= mouse[0] <= 625 and 300 <= mouse[1] <= 350
                    ):  # MAP 2
                        self.current_map = maps.map1
                        self.selector2_y = 300
                    if (
                        575 <= mouse[0] <= 625 and 360 <= mouse[1] <= 410
                    ):  # MAP 3
                        self.current_map = maps.map2
                        self.selector2_y = 360
                    if (
                        575 <= mouse[0] <= 625 and 460 <= mouse[1] <= 510
                    ):  # SOLO
                        self.players = 1
                        self.selector1_y = 460
                    if (
                        575 <= mouse[0] <= 625 and 520 <= mouse[1] <= 570
                    ):  # DUO
                        self.players = 2
                        self.selector1_y = 520

            pygame.display.flip()
