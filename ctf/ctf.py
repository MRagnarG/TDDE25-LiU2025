import pygame

pygame.init()
screen = pygame.display.set_mode((400,400))

from MainMenu import MainMenu
from gamestate import Gamestate
from ScoreMenu import ScoreMenu
from Sound import play_loop_music
from pygame.locals import *
from pygame.color import *

USA_score, Russia_score, Germany_score, Brazil_score = 0,0,0,0
score_list = [USA_score, Russia_score, Germany_score, Brazil_score]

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
            score_menu = ScoreMenu(score_list)
            current_scene = SCENE_SCORE
        game_state.clock.tick(game_state.FRAMERATE)
    
    elif current_scene == SCENE_SCORE:
        result = score_menu.run_screen()

        if result:
            game_state = Gamestate(main_menu.get_map(), main_menu.get_players())
            current_scene = SCENE_GAME
            print("sätter scene till: ", current_scene)

    
    # if main_menu.run_screen():

    #     game_state = Gamestate(main_menu.get_map(), main_menu.get_players())

    #     playing = True
    #     while playing:
            
    #         playing = game_state.handle_events()
    #         game_state.update()
    #         game_state.draw()
    #         if game_state.check_win():
    #             score_list = game_state.add_score(score_list)
    #             show_score = True
    #             score_menu = ScoreMenu(score_list)
    #             while score_menu.run_screen():
    #                 print("bruh")
    #         game_state.clock.tick(game_state.FRAMERATE)
    # else:
    #     running = False