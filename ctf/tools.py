import gameobjects
import images
import pymunk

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

# Copy the grass tile all over the level area
def init_grass(current_map, background):
    for x in range(0, current_map.width):
        for y in range(0, current_map.height):
            # The call to the function "blit" will copy the image
            # contained in "images.grass" into the "background"
            # image at the coordinates given as the second argument
            background.blit(
                images.grass, (x * images.TILE_SIZE, y * images.TILE_SIZE)
            )
# -- Create the boxes
def init_boxes(current_map, game_objects_list, space):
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
    
    space.add(*borders)

# --------------------------- COLLISION --------------------------

def collision_bullet_tank(arb, space, data, current_map):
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

def init_handlers(space, tanks_list, game_objects_list, current_map):
    tank_handler = space.add_collision_handler(1,2)
    box_handler = space.add_collision_handler(1,3)
    box_handler.pre_solve = collision_bullet_box
    tank_handler.pre_solve = collision_bullet_tank
    tank_handler.data["tanks_list"] = tanks_list
    tank_handler.data["game_objects_list"] = game_objects_list
    box_handler.data["game_objects_list"] = game_objects_list