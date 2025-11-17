import gameobjects
import images
import pymunk
import pygame
from pygame.locals import *
from pygame.color import *

# ---------------- INIT ---------------------------------------------


def init_tanks(current_map, space, tanks_list, game_objects_list):
    for i in range(0, len(current_map.start_positions)):
        # Get the starting position of the tank "i"
        pos = current_map.start_positions[i]
        # Create the tank, images.tanks contains the image representing the tank
        tank = gameobjects.Tank(pos[0], pos[1], pos[2], images.tanks[i], space)
        # Create the base, images.base contains the image representing the base
        base = gameobjects.GameVisibleObject(pos[0], pos[1], images.bases[i])
        # Add the tank to the list of tanks
        tanks_list.append(tank)
        # Add the base to the list of objects
        game_objects_list.append(base)

# Copy the desert tile all over the level area
def init_desert(current_map, background):
    for x in range(0, current_map.width):
        for y in range(0, current_map.height):
            # The call to the function "blit" will copy the image
            # contained in "images.desert" into the "background"
            # image at the coordinates given as the second argument
            background.blit(
                images.desert, (x * images.TILE_SIZE, y * images.TILE_SIZE)
            )
# -- Create the boxes


def init_boxes(current_map, game_objects_list, space):
    for x in range(0, current_map.width):
        for y in range(0, current_map.height):
            # Get the type of boxes
            box_type = current_map.boxAt(x, y)
            # If the box type is not 0 (aka desert tile), create a box
            if box_type != 0:
                # Create a "Box" using the box_type, aswell as the x,y coordinates,
                # and the pymunk space
                box = gameobjects.get_box_with_type(x, y, box_type, space=space)
                game_objects_list.append(box)


def create_borders(current_map, space):
    static_body = space.static_body
    w = current_map.width
    h = current_map.height
    borders = [
        pymunk.Segment(static_body, (0, 0), (w, 0), 0),
        pymunk.Segment(static_body, (w, 0), (w, h), 0),
        pymunk.Segment(static_body, (w, h), (0, h), 0),
        pymunk.Segment(static_body, (0, h), (0, 0), 0),
    ]

    for border in borders:
        border.collision_type = 4

    space.add(*borders)
    
# --------------------------- IMAGE TOOLS --------------------------

