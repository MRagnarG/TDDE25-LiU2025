import pygame
import sys

class ScoreMenu:

    def __init__(self, score):
        self.screen = pygame.display.set_mode((1400, 1400))
        self.running = True
        self.WHITE = (255, 255, 255)
        self.LIGHT_GRAY = (170, 170, 170)
        self.DARK_GRAY = (100, 100, 100)
        self.NEON_GREEN = (57, 255, 20)

    def run_screen(self):
        while self.running:
            self.screen.fill((60, 25, 60))
            mouse = pygame.mouse.get_pos()
            pygame.draw.rect(self.screen, self.NEON_GREEN, [100, 100, 200, 200])
            if 260 <= mouse[0] <= 460 and 150 <= mouse[1] <= 200:
                pygame.draw.rect(self.screen, self.LIGHT_GRAY, [260, 150, 200, 50])
            else:
                pygame.draw.rect(self.screen, self.DARK_GRAY, [260, 150, 200, 50])
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 260 <= mouse[0] <= 460 and 150 <= mouse[1] <= 200:
                        self.running = False
                        print("försöker sitt bästa")
                        #pygame.quit()
                        return False
            pygame.display.update()