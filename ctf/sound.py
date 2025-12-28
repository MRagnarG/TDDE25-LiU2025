import pygame
from gameobjects import *

# -- Initialise sounds
#  SHOOT_SOUND = pygame.mixer.Sound("soundfiles/cinematic-boom-335489.mp3")
CAPTURE_FLAG = pygame.mixer.Sound("soundfiles/Captured Flag.mp3")
BOX_HIT = pygame.mixer.Sound("soundfiles/BoxHurt.mp3")
BOX_BOOM = pygame.mixer.Sound("soundfiles/BoxBoom.mp3")
PANG = pygame.mixer.Sound("soundfiles/PangPang.mp3")
MAIN_MENU_MUSIC = pygame.mixer.music.load("soundfiles/CTF 0.5.mp3")
MAIN_LOOP_MUSIC = pygame.mixer.music.load("soundfiles/CTF game_loop_ 0.5.mp3")


def shoot_sound():
    # pygame.mixer.Sound.play(SHOOT_SOUND)
    pass


def captured_flag():
    pygame.mixer.Sound.play(CAPTURE_FLAG)


def box_hit():
    pygame.mixer.Sound.play(BOX_HIT)


def pang():
    pygame.mixer.Sound.play(PANG)


def box_boom():
    pygame.mixer.Sound.play(BOX_BOOM)


def play_loop_music():
    pygame.mixer.music.play(-1)
