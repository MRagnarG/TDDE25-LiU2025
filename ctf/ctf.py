import os
#os.environ['SDL_VIDEO_WINDOW_POS'] = ",50"
os.environ['SDL_VIDEO_CENTERED'] = '1'

import pygame

pygame.init()
screen = pygame.display.set_mode((400,400))

from MainMenu import MainMenu
from gamestate import Gamestate
from ScoreMenu import ScoreMenu
from Sound import play_loop_music
from pygame.locals import *
from pygame.color import *

USA_score, Russia_score, Germany_score, Brazil_score, Random_tank_1_score, Random_tank_2_score = 0, 0, 0, 0, 0, 0
score_list = [USA_score, Russia_score, Germany_score, Brazil_score, Random_tank_1_score, Random_tank_2_score]

play_loop_music()

SCENE_MENU = "menu"
SCENE_GAME = "game"
SCENE_SCORE = "score"
SCENE_QUIT = "quit"

current_scene = SCENE_MENU
running = True
main_menu = MainMenu()


while running:
    if current_scene == SCENE_MENU:
        result = main_menu.run_screen()
        
        if result:
            game_state = Gamestate(main_menu.get_map(), main_menu.get_players())
            current_scene = SCENE_GAME
        else:
            running = False

    elif current_scene == SCENE_GAME:
        running_game = game_state.handle_events()
        game_state.update()
        game_state.draw()

        if not running_game:
            running = False

        if game_state.check_win():
            score_list = game_state.add_score(score_list)
            score_menu = ScoreMenu()
            current_scene = SCENE_SCORE
        game_state.clock.tick(game_state.FRAMERATE)
    
    elif current_scene == SCENE_SCORE:
        result = score_menu.run_screen(score_list)

        if result:
            game_state = Gamestate(main_menu.get_map(), main_menu.get_players())
            current_scene = SCENE_GAME
            print("sätter scene till: ", current_scene)

