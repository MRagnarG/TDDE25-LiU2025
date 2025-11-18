import pygame
import sys
# Initialize Pygame
class MainMenu:

    def __init__(self, screen):
        self.screen = screen
        pygame.display.set_caption("Game Menu")
        self.start_game = False

        self.WHITE = (255, 255, 255)
        self.LIGHT_GRAY = (170, 170, 170)
        self.DARK_GRAY = (100, 100, 100)
        
        font = pygame.font.SysFont('Corbel', 35)
        self.play_text = font.render('Play', True, self.WHITE)
        self.quit_text = font.render('Quit', True, self.WHITE)
    # Colors

    def run_screen(self):
        running = True
        while running:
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
            # Add text
            self.screen.blit(self.play_text, (320, 160))
            self.screen.blit(self.quit_text, (320, 260))
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 260 <= mouse[0] <= 460 and 150 <= mouse[1] <= 200:
                        running = False
                        print("borde returna true nu")
                        pygame.quit()
                        return True
                    if 260 <= mouse[0] <= 460 and 250 <= mouse[1] <= 300:
                        pygame.quit()
                        sys.exit()
            pygame.display.update()