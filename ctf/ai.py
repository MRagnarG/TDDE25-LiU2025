""" This file contains function and classes for the Artificial Intelligence used in the game."""

import math
from collections import defaultdict, deque
from images import TILE_SIZE
import pymunk
from pymunk import Vec2d
import gameobjects
import pygame
from gameobjects import Box

# NOTE: use only 'map0' during development!

MIN_ANGLE_DIF = math.radians(3)  # 3 degrees, a bit more than we can turn each tick


def angle_between_vectors(vec1, vec2):
    """ Since Vec2d operates in a cartesian coordinate space we have to
        convert the resulting vector to get the correct angle for our space.
    """
    vec = vec1 - vec2
    vec = vec.perpendicular()
    return vec.angle


def periodic_difference_of_angles(angle1, angle2):
    """ Compute the signed smallest difference angle1 - angle2 in [-pi, pi].
    """
    diff = angle1 - angle2
    diff = (diff + math.pi) % (2 * math.pi) - math.pi
    return diff


def tile_to_world(tile_vec2d):
    return Vec2d(tile_vec2d.x + 0.5, tile_vec2d.y + 0.5)


class Ai:
    """ A simple ai that finds the shortest path to the target using
    a breadth first search. Also capable of shooting other tanks and or wooden
    boxes. """

    def __init__(self, tank, game_objects_list, tanks_list, space, currentmap):
        self.tank = tank
        self.game_objects_list = game_objects_list
        self.tanks_list = tanks_list
        self.space = space
        self.currentmap = currentmap
        self.flag = None
        self.max_x = currentmap.width - 1
        self.max_y = currentmap.height - 1
        self.last_repath = 0
        self.repath_interval = 100

        self.path = deque()
        self.move_cycle = self.move_cycle_gen()
        self.update_grid_pos()

    def update_grid_pos(self):
        """ This should only be called in the beginning, or at the end of a move_cycle.
        """
        self.grid_pos = self.get_tile_of_position(self.tank.body.position)

    def decide(self):
        """ Main decision function that gets called on every tick of the game.
        """
        # now = pygame.time.get_ticks()

        # if not self.path:
        #     self.update_path()
        #     return

        # if now - self.last_repath > 60:
        #     self.last_repath = now
        #     self.update_path()
        #     return
        self.update_path()

        self.maybe_shoot()

        try:
            next(self.move_cycle)
        except StopIteration:
            self.path.clear()
            self.move_cycle = None
        return

    def maybe_shoot(self):
        """ Makes a raycast query in front of the tank. If another tank
        or a wooden box is found, then we shoot.
        """
        angle = self.tank.body.angle + math.pi / 2

        direction = Vec2d(math.cos(angle), math.sin(angle))

        start_offset = 0.5
        max_range = max(self.currentmap.width, self.currentmap.height) + 1

        start = self.tank.body.position + direction * start_offset
        end = self.tank.body.position + direction * max_range

        res = self.space.segment_query_first(start, end, 0, pymunk.ShapeFilter())

        if res is None or not hasattr(res, "shape"):
            return

        target_obj = getattr(res.shape, "parent", None)
        if target_obj is None:
            return

        if isinstance(target_obj, gameobjects.Tank) and target_obj is not self.tank:
            self.tank.shoot(self.space, self.game_objects_list)
        elif isinstance(target_obj, gameobjects.Box) and getattr(target_obj, "destructable", False):
            self.tank.shoot(self.space, self.game_objects_list)

    def move_cycle_gen(self):
        """ A generator that iteratively goes through all the required steps
        to move to our goal.
        """
        while self.path:
            goal_tile = self.path.popleft()
            goal_world_pos = tile_to_world(goal_tile)

            while True:
                goal_angle = angle_between_vectors(self.tank.body.position, goal_world_pos)
                angle_diff = periodic_difference_of_angles(goal_angle, self.tank.body.angle)

                if abs(angle_diff) <= MIN_ANGLE_DIF:
                    self.tank.stop_turning()
                    break

                self.tank.stop_moving()
                if angle_diff > 0:
                    self.tank.turn_right()
                else:
                    self.tank.turn_left()
                yield

            prev_distance = self.tank.body.position.get_distance(goal_world_pos)

            while True:
                self.tank.accelerate()
                yield

                current_distance = self.tank.body.position.get_distance(goal_world_pos)

                if current_distance > prev_distance:
                    self.tank.stop_moving()
                    break

                prev_distance = current_distance

            self.update_grid_pos()

            if self.grid_pos == goal_tile:
                self.path.popleft()
            else:
                self.path.clear()
                break

        self.tank.stop_moving()
        self.tank.stop_turning()

    def bfs(self, allow_metal):
        current_tile = self.grid_pos
        target_tile = self.get_target_tile()

        if current_tile == target_tile:
            return []

        queue = deque([(current_tile, [current_tile])])
        visited = set()
        visited.add(current_tile.int_tuple)

        while queue:
            node, path = queue.popleft()

            if node == target_tile:
                return path

            for neighbour in self.get_tile_neighbors(node, allow_metal):
                if neighbour.int_tuple not in visited:
                    visited.add(neighbour.int_tuple)
                    queue.append((neighbour, path + [neighbour]))

        return []

    def find_shortest_path(self):
        """ A simple Breadth First Search using integer coordinates as our nodes.
        Edges are calculated as we go, using an external function.
        """
        path = self.bfs(allow_metal=False)
        if path:
            return path
        return self.bfs(allow_metal=True)

    def update_path(self):
        """ Recomputes a new path to the current target tile.
        This function updates the AI tank's grid position, calculates a new
        shortest path, and initializes a fresh movement cycle. If no valid
        path is found, the current path and movement cycle are cleared.
        """
        self.update_grid_pos()
        new_path = self.find_shortest_path()

        if not new_path:
            self.path.clear()
            return

        self.path = deque(new_path[1:])
        self.move_cycle = self.move_cycle_gen()

    def get_target_tile(self):
        """ Returns position of the flag if we don't have it. If we do have the flag,
        return the position of our home base.
        """
        if self.tank.flag is not None:
            x, y = self.tank.start_position
        else:
            self.get_flag()
            x, y = self.flag.x, self.flag.y
        return Vec2d(int(x), int(y))

    def get_flag(self):
        """ This has to be called to get the flag, since we don't know
        where it is when the Ai object is initialized.
        """
        if self.flag is None:
            for obj in self.game_objects_list:
                if isinstance(obj, gameobjects.Flag):
                    self.flag = obj
                    break
        return self.flag

    def get_tile_of_position(self, position_vector):
        """ Converts and returns the float position of our tank to an integer position.
        """
        x, y = position_vector
        return Vec2d(int(x), int(y))

    def get_tile_neighbors(self, coord_vec, allow_metal):
        """ Returns all bordering grid squares of the input coordinate.
        A bordering square is only considered accessible if it is grass
        or a wooden box.
        """
        x, y = int(coord_vec.x), int(coord_vec.y)
        neighbors = [
            Vec2d(x + 1, y),
            Vec2d(x - 1, y),
            Vec2d(x, y + 1),
            Vec2d(x, y - 1),
        ]
        return [n for n in neighbors if self.filter_tile_neighbors(n, allow_metal)]

    def get_box_at(self, x, y):
        """Return the Box object currently occupying tile (x, y), or None."""
        for obj in self.game_objects_list:
            if isinstance(obj, Box):
                bx = int(obj.body.position.x)
                by = int(obj.body.position.y)
                if bx == x and by == y:
                    return obj
        return None

    def filter_tile_neighbors(self, coord, allow_metal):
        """ Used to filter the tile to check if it is a neighbor the tank can move into.
        """
        x, y = int(coord.x), int(coord.y)

        if not (0 <= x <= self.max_x and 0 <= y <= self.max_y):
            return False

        tile = self.currentmap.boxAt(x, y)
        if tile == 0:
            return True
        if tile == 2:
            return True
        if tile == 3:
            box = self.get_box_at(x, y)
            if box is None:
                return True
            return allow_metal
        return False
