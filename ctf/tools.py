import gameobjects
import images
import pygame
import pymunk
from pygame.color import *
from pygame.locals import *
from pygame.color import *
from sound import *

# ---------------- INIT OBJECTS---------------------------------


def init_tanks(current_map, space, tanks_list, bases_list):
    """Generate the tanks on each spawn position, with own base and image.
    """
    for i in range(0, len(current_map.start_positions)):
        # Get the starting position of the tank "i"
        pos = current_map.start_positions[i]
        # Create the tank, images.tanks contains the image of each tank
        tank = gameobjects.Tank(pos[0], pos[1], pos[2], images.tanks[i], space)
        # Create the base, images.base contains the image of each base
        base = gameobjects.GameVisibleObject(pos[0], pos[1], images.bases[i])
        # Add the tank to the list of tanks
        tanks_list.append(tank)
        # Add the base to the list of objects
        bases_list.append(base)


# Copy the desert tile all over the level area
def init_desert(current_map, background):
    """Generate the background with desert tiles texture.
    """
    for x in range(0, current_map.width):
        for y in range(0, current_map.height):
            # Applies desert texture to the background Surface
            background.blit(
                images.desert, (x * images.TILE_SIZE, y * images.TILE_SIZE)
            )


# -- Create the boxes

def init_boxes(current_map, game_objects_list, space):
    """Generate the boxes on each spawn position, with own image.
    """
    for x in range(0, current_map.width):
        for y in range(0, current_map.height):
            # Get the type of boxes
            box_type = current_map.boxAt(x, y)
            # If the box type is not 0 (aka desert tile), create a box
            if box_type != 0:
                # Create a "Box" using the box_type, aswell as the x,y coordinates,
                # and the pymunk space
                box = gameobjects.get_box_with_type(
                    x, y, box_type, space=space
                )
                game_objects_list.append(box)

# -- Create the borders

def create_borders(current_map, space):
    """Spawns physical borders to the screen.
    """
    static_body = space.static_body
    w = current_map.width
    h = current_map.height
    # Defines each border position and limits.
    borders = [
        pymunk.Segment(static_body, (0, 0), (w, 0), 0),
        pymunk.Segment(static_body, (w, 0), (w, h), 0),
        pymunk.Segment(static_body, (w, h), (0, h), 0),
        pymunk.Segment(static_body, (0, h), (0, 0), 0),
    ]

    for border in borders:
        border.collision_type = 4
    # Adds it to the physical space.
    space.add(*borders)


# --------------------------- COLLISION TOOLS --------------------------


def collision_bullet_box(arb, space, data):
    """ Handles collision with boxes.
    """
    bullet_shape = arb.shapes[0]
    box_shape = arb.shapes[1]
    bullet = bullet_shape.parent
    box = box_shape.parent

    # Removes the bullet since it hits the box.
    space.remove(bullet_shape, bullet_shape.body)
    if bullet in data["game_objects_list"]:
        data["game_objects_list"].remove(bullet)

    if box.destructable and box in data["game_objects_list"]:
        box.life -= bullet.damage
        exp_x = box.body.position.x
        exp_y = box.body.position.y

        # Handles hit effect based on box life
        if box.life > 0:
            box.sprite = images.broken_box
            box_hit()


        elif box.life <= 0:
            hit_effect = gameobjects.HitEffect(
                exp_x,
                exp_y,
                data["game_objects_list"],
                images.box_explosion,
                bullet,
            )
            box_boom()
            data["game_objects_list"].remove(box)
            space.remove(box_shape, box_shape.body)
            data["game_objects_list"].append(hit_effect)

    # Removes the bullet trail since bullet hits the border.
    trail = bullet.trail
    if trail in data["game_objects_list"]:
        data["game_objects_list"].remove(trail)

    return False


def collision_bullet_border(arb, space, data):
    """ Handles collision with borders.
    """
    bullet_shape = (
        arb.shapes[0] if arb.shapes[0].collision_type == 1 else arb.shapes[1]
    )
    bullet = bullet_shape.parent

    # Removes the bullet from physical space since it hits the border.
    space.remove(bullet_shape, bullet_shape.body)
    if bullet in data["game_objects_list"]:
        data["game_objects_list"].remove(bullet)
    # Removes the bullet trail since bullet hits the border.
    trail = bullet.trail
    if trail in data["game_objects_list"]:
        data["game_objects_list"].remove(trail)

    return False


def collision_bullet_tank(arb, space, data):
    """ Handles collision with tanks.
    """
    bullet_shape = arb.shapes[0]
    tank_shape = arb.shapes[1]
    bullet = bullet_shape.parent
    tank = tank_shape.parent

    hit_x = tank.body.position.x
    hit_y = tank.body.position.y

    if tank != bullet.parent:
        if (tank.body.position - bullet.body.position).length <= 0.5:
            hit_x = bullet.body.position.x
            hit_y = bullet.body.position.y

        tank.life -= bullet.damage

        if bullet in data["game_objects_list"]:
            data["game_objects_list"].remove(bullet)

        if getattr(tank, "flag", None) is not None:
            flag = tank.flag
            flag.is_on_tank = False
            flag.x = tank.body.position.x
            flag.y = tank.body.position.y
            tank.flag = None

        # Removes the bullet trail since bullet hits the border.
        trail = bullet.trail
        if trail in data["game_objects_list"]:
            trail = bullet.trail
            data["game_objects_list"].remove(trail)

        # Handles hit effect based on tank life
        if tank.life > 0:
            tank_hit = gameobjects.HitEffect(
                hit_x,
                hit_y,
                data["game_objects_list"],
                images.tank_hit,
                bullet,
            )

        elif tank.life <= 0:
            tank_hit = gameobjects.HitEffect(
                tank.body.position.x,
                tank.body.position.y,
                data["game_objects_list"],
                images.explosion,
                bullet,
            )
            tank.body.position = tank.start_position
            tank.body.orientation = tank.start_orientation
            tank.body.velocity = pymunk.Vec2d(0, 0)
            tank.life = 30 # Reset it's life, since it has spawned.

        # Removes the bullet from physical space since it hits the tank.
        space.remove(bullet_shape, bullet_shape.body)

        if tank_hit:
            data["game_objects_list"].append(tank_hit)

    return False
