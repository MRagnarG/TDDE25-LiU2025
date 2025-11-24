import pygame
import sys
import maps
from pygame.locals import *

# Initialize Pygame
class MainMenu:

    def __init__(self):
        #self.screen = screen
        pygame.display.set_caption("Game Menu")

        self.current_map = maps.map0
        self.screen = pygame.display.set_mode((1400, 1400))
        self.start_game = False
        self.running = True
        self.players = 1


        self.selector1_x = 500
        self.selector1_y = 450
        self.selector2_x = 500
        self.selector2_y = 250


        self.WHITE = (255, 255, 255)
        self.LIGHT_GRAY = (170, 170, 170)
        self.DARK_GRAY = (100, 100, 100)
        self.NEON_GREEN = (57, 255, 20)
        
        font = pygame.font.SysFont('Corbel', 35)
        titlefont = pygame.font.SysFont('Corbel', 50)
        smallfont = pygame.font.SysFont('Corbel', 15)
        self.play_text = font.render('Play', True, self.WHITE)
        self.quit_text = font.render('Quit', True, self.WHITE)
        self.title_text = titlefont.render('Capture The Flag', True, self.WHITE)
        self.map_text = font.render('Map Selector', True, self.WHITE)
        self.map1_text = smallfont.render('Map1', True, self.WHITE)
        self.map2_text = smallfont.render('Map2', True, self.WHITE)
        self.map3_text = smallfont.render('Map3', True, self.WHITE)

        self.gamemode_text = font.render('Mode Selector', True, self.WHITE)
        self.solo_text = smallfont.render('SOLO', True, self.WHITE)
        self.duo_text = smallfont.render('DUO', True, self.WHITE)

    # Colors

    def get_map(self):
        return self.current_map

    def get_players(self):
        return self.players

    def run_screen(self):
        while self.running:
            self.screen.fill((60, 25, 60))
            mouse = pygame.mouse.get_pos()
            # Draw buttons

            if 260 <= mouse[0] <= 460 and 150 <= mouse[1] <= 200:
                pygame.draw.rect(self.screen, self.LIGHT_GRAY, [260, 150, 200, 50])
            else:
                pygame.draw.rect(self.screen, self.DARK_GRAY, [260, 150, 200, 50])

            if 260 <= mouse[0] <= 460 and 250 <= mouse[1] <= 300:
                pygame.draw.rect(self.screen, self.LIGHT_GRAY, [260, 250, 200, 50])
            else:
                pygame.draw.rect(self.screen, self.DARK_GRAY, [260, 250, 200, 50])

            if 500 <= mouse[0] <= 550 and 250 <= mouse[1] <= 300:
                 pygame.draw.rect(self.screen, self.LIGHT_GRAY, [500, 250, 50, 50])
            else:
                 pygame.draw.rect(self.screen, self.DARK_GRAY, [500, 250, 50, 50])

            if 575 <= mouse[0] <= 625 and 250 <= mouse[1] <= 300:
                 pygame.draw.rect(self.screen, self.LIGHT_GRAY, [575, 250, 50, 50])
            else:
                 pygame.draw.rect(self.screen, self.DARK_GRAY, [575, 250, 50, 50])

            if 650 <= mouse[0] <= 700 and 250 <= mouse[1] <= 300:
                 pygame.draw.rect(self.screen, self.LIGHT_GRAY, [650, 250, 50, 50])
            else:
                 pygame.draw.rect(self.screen, self.DARK_GRAY, [650, 250, 50, 50])

            if 500 <= mouse[0] <= 550 and 450 <= mouse[1] <= 500:
                 pygame.draw.rect(self.screen, self.LIGHT_GRAY, [500, 450, 50, 50])
            else:
                 pygame.draw.rect(self.screen, self.DARK_GRAY, [500, 450, 50, 50])

            if 575 <= mouse[0] <= 625 and 450 <= mouse[1] <= 500:
                 pygame.draw.rect(self.screen, self.LIGHT_GRAY, [575, 450, 50, 50])
            else:
                 pygame.draw.rect(self.screen, self.DARK_GRAY, [575, 450, 50, 50])

            pygame.draw.rect(self.screen, self.NEON_GREEN, [self.selector1_x, self.selector1_y, 50, 5])
            pygame.draw.rect(self.screen, self.NEON_GREEN, [self.selector2_x, self.selector2_y, 50, 5])
                 
            # def draw_buttons(x_pos, y_pos, x_size, y_size, color):
            #     pygame.draw.rect(self.screen, color, [x_pos, y_pos, x_size, y_size])


            # if 360 <= mouse[0] <= 560 and 350 <= mouse[1] <= 500:
            #     pygame.draw.rect(self.screen, self.LIGHT_GRAY, [360, 250, 100, 50])
            # else:
            #     pygame.draw.rect(self.screen, self.DARK_GRAY, [360, 250, 100, 50])

            # Add text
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
            # Event handling
            for event in pygame.event.get():
        # Check if we receive a QUIT event (for instance, if the user press the
        # close button of the wiendow) or if the user press the escape key.
                if event.type == QUIT or (
                event.type == KEYDOWN and event.key == K_ESCAPE
            ):
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 260 <= mouse[0] <= 460 and 150 <= mouse[1] <= 200:
                        self.running = False
                        #pygame.quit()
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
                        print("typ ritad?")

            pygame.display.update()
            