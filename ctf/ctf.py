import pygame

pygame.init()
pygame.display.set_mode((0, 0))

from gamestate import Gamestate
from Sound import play_loop_music
from pygame.locals import *
from pygame.color import *
import pymunk
import ai
from gameobjects import *
from tools import *

USA_score, Russia_score, Germany_score, Brazil_score = 0, 0, 0, 0
score_list = [USA_score, Russia_score, Germany_score, Brazil_score]

play_loop_music()
running = True
game_state = Gamestate()

while running:
    running = game_state.handle_events()
    game_state.update()
    game_state.draw()
    if game_state.check_win():
        print(score_list)
        score_list = game_state.add_score(score_list)
        print(score_list)
        game_state = Gamestate()

    game_state.clock.tick(game_state.FRAMERATE)
