import pygame
from gameobjects import *

if not pygame.mixer.get_init():
    pygame.mixer.init()

# -- Initialise sounds
#  SHOOT_SOUND = pygame.mixer.Sound("soundfiles/cinematic-boom-335489.mp3")
CAPTURE_FLAG = pygame.mixer.Sound("soundfiles/Captured Flag.mp3")
BOX_HIT = pygame.mixer.Sound("soundfiles/BoxHurt.mp3")
BOX_BOOM = pygame.mixer.Sound("soundfiles/BoxBoom.mp3")
PANG = pygame.mixer.Sound("soundfiles/PangPang.mp3")
MAIN_MENU_MUSIC = pygame.mixer.music.load("soundfiles/CTF 0.5.mp3")
MAIN_LOOP_MUSIC = pygame.mixer.music.load("soundfiles/CTF game_loop_ 0.5.mp3")


def captured_flag():
    """Play sound for capturing the flag."""
    pygame.mixer.Sound.play(CAPTURE_FLAG)
    pass


def box_hit():
    """Play sound for hitting a box with a bullet."""
    pygame.mixer.Sound.play(BOX_HIT)
    pass


def pang():
    """Play sound for shooting."""
    pygame.mixer.Sound.play(PANG)
    pass


def box_boom():
    """Play sound for breaking a box with a bullet."""
    pygame.mixer.Sound.play(BOX_BOOM)
    pass


def play_loop_music():
    """Play looping music for the game."""
    pygame.mixer.music.play(-1)
    pass
