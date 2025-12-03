import pygame
from gameobjects import *
# -- Initialise sounds
SHOOT_SOUND = pygame.mixer.Sound("soundfiles/cinematic-boom-335489.mp3")
MAIN_MENU_MUSIC = pygame.mixer.music.load("soundfiles/CTF 0.5.mp3")
MAIN_LOOP_MUSIC = pygame.mixer.music.load("soundfiles/CTF game_loop_ 0.5.mp3")


def shoot_sound():
    # pygame.mixer.Sound.play(SHOOT_SOUND)
    pass


def play_loop_music():
    # pygame.mixer.music.play(-1)
    pass
