"""Main file for the game."""

import pygame
from pygame.locals import *
from pygame.color import *
import pymunk

# ----- Initialisation ----- #

# -- Initialise the display
pygame.init()
pygame.display.set_mode()

# -- Initialise the clock
clock = pygame.time.Clock()

# -- Initialise the physics engine
space = pymunk.Space()
space.gravity = (0.0, 0.0)
space.damping = 0.1  # Adds friction to the ground for all objects

# -- Import from the ctf framework
# The framework needs to be imported after initialisation of pygame
import ai
import images
import gameobjects
import maps
from tools import *
from Sound import play_loop_music

# -- Constants
FRAMERATE = 60

# -- Variables
#   Define the current level
current_map = maps.map0
#   List of all game objects
game_objects_list = []
tanks_list = []
bases_list = []

# -- Resize the screen to the size of the current level
screen = pygame.display.set_mode(current_map.rect().size)

# Genereate the Background
background = pygame.Surface(screen.get_size())

# -- Create the flag
flag = gameobjects.Flag(
    current_map.flag_position[0], current_map.flag_position[1]
)
# Adds it to the game_objects list
game_objects_list.append(flag)

# -- Create borders
create_borders(current_map, space)
# -- Create desert
init_desert(current_map, background)
# -- Create the boxes
init_boxes(current_map, game_objects_list, space)
# -- Create the tanks and the bases
init_tanks(current_map, space, tanks_list, bases_list)


# Collisions
def collision_bullet_tank(arb, space, data):
    bullet_shape = arb.shapes[0]
    tank_shape = arb.shapes[1]
    bullet = bullet_shape.parent
    tank = tank_shape.parent
    tank.life -= bullet.damage

    if tank != data["tanks_list"][0]:
        exp_x = tank.body.position.x
        exp_y = tank.body.position.y
        explosion = gameobjects.Explosion(exp_x, exp_y, data["game_objects_list"])
        data["game_objects_list"].append(explosion)
        space.remove(bullet_shape, bullet_shape.body)
        if bullet in data["game_objects_list"]:
            data["game_objects_list"].remove(bullet)
       
        trail = bullet.trail
        if trail in data["game_objects_list"]:
            trail = bullet.trail
            data["game_objects_list"].remove(trail)

        if getattr(tank, "flag", None) is not None:
            flag = tank.flag
            flag.is_on_tank = False
            flag.x = tank.body.position.x
            flag.y = tank.body.position.y
            tank.flag = None
            tank.life == 30

        if tank.life == 0:
            tank.body.position = tank.start_position
            tank.body.velocity = pymunk.Vec2d(0, 0)
            tank.life = 30

    return False


def collision_bullet_box(arb, space, data):
    bullet_shape = arb.shapes[0]
    box_shape = arb.shapes[1]

    bullet = bullet_shape.parent
    box = box_shape.parent

    if box.destructable:
        box.life -= bullet.damage
        exp_x = box.body.position.x
        exp_y = box.body.position.y
        explosion = gameobjects.Explosion(exp_x, exp_y, data["game_objects_list"])
        data["game_objects_list"].append(explosion)

    space.remove(bullet_shape, bullet_shape.body)
    trail = bullet.trail
    if trail in data["game_objects_list"]:
        trail = bullet.trail
        data["game_objects_list"].remove(trail)

    if bullet in data["game_objects_list"]:
        data["game_objects_list"].remove(bullet)

    if box.destructable and box in data["game_objects_list"] and box.life == 0:
        data["game_objects_list"].remove(box)
        space.remove(box_shape, box_shape.body)

    return False


def collision_bullet_border(arb, space, data):
    bullet_shape = (
        arb.shapes[0] if arb.shapes[0].collision_type == 1 else arb.shapes[1]
    )
    bullet = bullet_shape.parent

    space.remove(bullet_shape, bullet_shape.body)

    if bullet in data["game_objects_list"]:
        data["game_objects_list"].remove(bullet)

    trail = bullet.trail
    game_objects_list.remove(trail)

    return False


# Create handler


tank_handler = space.add_collision_handler(1, 2)
box_handler = space.add_collision_handler(1, 3)
border_handler = space.add_collision_handler(1, 4)
box_handler.pre_solve = collision_bullet_box
tank_handler.pre_solve = collision_bullet_tank
border_handler.pre_solve = collision_bullet_border
tank_handler.data["tanks_list"] = tanks_list
tank_handler.data["game_objects_list"] = game_objects_list
box_handler.data["game_objects_list"] = game_objects_list
border_handler.data["game_objects_list"] = game_objects_list

play_loop_music()
# ----- Main Loop -----#

# -- Control whether the game run
running = True

skip_update = 0

while running:
    pygame.event.get()
    pressed = pygame.key.get_pressed()
    tank = tanks_list[0]

    if pressed[K_ESCAPE]:
        running = False

    if pressed[K_SPACE]:
        tank.shoot(space, game_objects_list)

    if pressed[K_w]:
        tank.accelerate()
    elif pressed[K_s]:
        tank.decelerate()
    else:
        tank.stop_moving()

    if pressed[K_a]:
        tank.turn_left()
    elif pressed[K_d]:
        tank.turn_right()
    else:
        tank.stop_turning()

    for tank in tanks_list:
        tank.try_grab_flag(flag)
        tank.post_update()
        if tank.has_won():
            exit()  # SKA TAS BORT SEDAN!

    # -- Update physics
    if skip_update == 0:
        # Loop over all the game objects and update their speed in function of their
        # acceleration.
        for obj in game_objects_list:
            obj.update()
        skip_update = 2
    else:
        skip_update -= 1

    # Check collisions and update the objects position
    space.step(1 / FRAMERATE)

    # Update object that depends on an other object position (for instance a flag)
    for obj in game_objects_list:
        obj.post_update()

    # -- Update Display

    screen.blit(background, (0, 0))

    for base in bases_list:
        base.update_screen(screen)
        base.update()

    for tanks in tanks_list:
        tanks.update()
        tanks.update_screen(screen)
        if tank.has_shoot:
            pass

    for obj in game_objects_list:
        obj.update_screen(screen)

    # Redisplay the entire screen (see double buffer technique)
    pygame.display.flip()

    # Control the game framerate
    clock.tick(FRAMERATE)
