import pygame

pygame.init()
screen = pygame.display.set_mode((400,400))

import maps

from MainMenu import MainMenu
from gamestate import Gamestate
from Sound import play_loop_music
from pygame.locals import *
from pygame.color import *

USA_score, Russia_score, Germany_score, Brazil_score = 0,0,0,0
score_list = [USA_score, Russia_score, Germany_score, Brazil_score]

play_loop_music()
running = True
main_menu = MainMenu()


while running:
    
    if main_menu.run_screen():

        game_state = Gamestate(main_menu.get_map(), main_menu.get_players())

        playing = True
        while playing:
            playing = game_state.handle_events()
            game_state.update()
            game_state.draw()
            if game_state.check_win():
                print(score_list)
                score_list = game_state.add_score(score_list)
                print(score_list)
                game_state = Gamestate(main_menu.get_map(), main_menu.get_players())
            
            game_state.clock.tick(game_state.FRAMERATE)
    else:
        running = False