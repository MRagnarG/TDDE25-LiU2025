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

# -- Constants
FRAMERATE = 60

# -- Variables
#   Define the current level
current_map = maps.map0
#   List of all game objects
game_objects_list = []
tanks_list = []

# -- Resize the screen to the size of the current level
screen = pygame.display.set_mode(current_map.rect().size)

# Genereate the Background
background = pygame.Surface(screen.get_size())


# Copy the grass tile all over the level area
for x in range(0, current_map.width):
    for y in range(0, current_map.height):
        # The call to the function "blit" will copy the image
        # contained in "images.grass" into the "background"
        # image at the coordinates given as the second argument
        background.blit(
            images.grass, (x * images.TILE_SIZE, y * images.TILE_SIZE)
        )
# -- Create the boxes
for x in range(0, current_map.width):
    for y in range(0, current_map.height):
        # Get the type of boxes
        box_type = current_map.boxAt(x, y)
        # If the box type is not 0 (aka grass tile), create a box
        if box_type != 0:
            # Create a "Box" using the box_type, aswell as the x,y coordinates,
            # and the pymunk space
            box = gameobjects.get_box_with_type(x, y, box_type, space=space)
            game_objects_list.append(box)

# -- Create the tanks and the bases
# Loop over the starting poistion
for i in range(0, len(current_map.start_positions)):
    # Get the starting position of the tank "i"
    pos = current_map.start_positions[i]
    # Uses tank position to set base postion
    pos_b = pos
    # Create the tank, images.tanks contains the image representing the tank
    tank = gameobjects.Tank(pos[0], pos[1], pos[2], images.tanks[i], space)
    # Create the base, images.base contains the image representing the base
    base = gameobjects.GameVisibleObject(pos[0], pos[1], images.bases[i])
    # Add the tank to the list of tanks
    tanks_list.append(tank)
    # Add the base to the list of objects
    game_objects_list.append(base)


# -- Create the flag
flag = gameobjects.Flag(
    current_map.flag_position[0], current_map.flag_position[1]
)
# Adds it to the game_objects list
game_objects_list.append(flag)

#   Create borders
static_body = space.static_body
w = current_map.width
h = current_map.height
borders = [
    pymunk.Segment(static_body, (0, 0), (w, 0), 0),
    pymunk.Segment(static_body, (w, 0), (w, h), 0),
    pymunk.Segment(static_body, (w, h), (0, h), 0),
    pymunk.Segment(static_body, (0, h), (0, 0), 0),
]

space.add(*borders)

def collision_bullet_tank(arb, space, data):
    bullet_shape = arb.shapes[0]
    tank_shape = arb.shapes[1]
    bullet = bullet_shape.parent
    tank = tank_shape.parent

    if tank != data["tanks_list"][0]:
        space.remove(bullet_shape, bullet_shape.body)
        space.remove(tank_shape, tank_shape.body)
        tank.body.position = current_map.flag_position[0], current_map.flag_position[1]
        data["game_objects_list"].remove(bullet)
    return False

def collision_bullet_box(arb, space, data):
    bullet_shape = arb.shapes[0]
    box_shape = arb.shapes[1]
    bullet = bullet_shape.parent
    box = box_shape.parent
    space.remove(bullet_shape, bullet_shape.body)
    data["game_objects_list"].remove(bullet)
    if box.destructable and box in data["game_objects_list"]:
        data["game_objects_list"].remove(box)
        space.remove(box_shape, box_shape.body)
    return False

#Create handler
tank_handler = space.add_collision_handler(1,2)
box_handler = space.add_collision_handler(1,3)
box_handler.pre_solve = collision_bullet_box
tank_handler.pre_solve = collision_bullet_tank
tank_handler.data["tanks_list"] = tanks_list
tank_handler.data["game_objects_list"] = game_objects_list
box_handler.data["game_objects_list"] = game_objects_list





# ----- Main Loop -----#

# -- Control whether the game run
running = True

skip_update = 0

moving = 0  # Lade till variabler som lagrar vilka knappar som är nedtryckta eller om ingen knapp är tryckt
turning = 0  # Det förhindrar att tanken stannar helt plötsligt

while running:
    # -- Handle the events
    for event in pygame.event.get():
        # Check if we receive a QUIT event (for instance, if the user press the
        # close button of the wiendow) or if the user press the escape key.
        if event.type == QUIT or (
            event.type == KEYDOWN and event.key == K_ESCAPE
        ):
            running = False
    pressed = pygame.key.get_pressed()
    tank = tanks_list[0]

    if pressed[K_SPACE]:
        tanks_list[0].shoot(space, game_objects_list)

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

    #   Check collisions and update the objects position
    space.step(1 / FRAMERATE)

    #   Update object that depends on an other object position (for instance a flag)
    for obj in game_objects_list:
        obj.post_update()



    # -- Update Display

    screen.blit(background, (0, 0))

    for obj in game_objects_list:
        obj.update_screen(screen)

    for tanks in tanks_list:
        tanks.update()
        tanks.update_screen(screen)
        if tank.has_shoot:
            pass

    #   Redisplay the entire screen (see double buffer technique)
    pygame.display.flip()

    #   Control the game framerate
    clock.tick(FRAMERATE)