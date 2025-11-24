""" This file contains function and classes for the Artificial Intelligence used in the game.
"""

import math
from collections import defaultdict, deque

import pymunk
from pymunk import Vec2d
import gameobjects

# NOTE: use only 'map0' during development!

MIN_ANGLE_DIF = math.radians(3)   # 3 degrees, a bit more than we can turn each tick


def angle_between_vectors(vec1, vec2):
    """ Since Vec2d operates in a cartesian coordinate space we have to
        convert the resulting vector to get the correct angle for our space.
    """
    vec = vec1 - vec2
    vec = vec.perpendicular()
    return vec.angle


def periodic_difference_of_angles(angle1, angle2):
    """ Compute the difference between two angles.
    """
    diff = angle1 - angle2
    diff = (diff + math.pi) % (2 * math.pi)
    return diff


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
        self.max_x = self.currentmap.width - 1
        self.max_y = self.currentmap.height - 1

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
        # print("oogabooga decide körs")  # Debug
        if not self.path:
            self.path = self.find_shortest_path()
            self.move_cycle = self.move_cycle_gen()
            return

        self.maybe_shoot()
        next(self.move_cycle)

    def maybe_shoot(self):
        """ Makes a raycast query in front of the tank. If another tank
            or a wooden box is found, then we shoot.
        """
        pass  # To be implemented

    def move_cycle_gen(self):
        """ A generator that iteratively goes through all the required steps
            to move to our goal.
        """
        while True:
            self.path = self.find_shortest_path()
            if not self.path:
                self.tank.stop_moving()
                self.tank.stop_turning()
                yield
                continue

            next_tile = self.path.popleft()
            goal_position = pymunk.Vec2d(next_tile.x + 0.5, next_tile.y + 0.5)
            print("grid_pos:", self.grid_pos,
      "next_tile:", next_tile,
      "tank_pos:", self.tank.body.position,
      "goal_pos:", goal_position)

            while True:
                to_goal = goal_position - self.tank.body.position
                if to_goal.length < 0.1:
                    break
                target_angle = angle_between_vectors(goal_position, self.tank.body.position)
                angle_dif = periodic_difference_of_angles(target_angle, self.tank.body.angle)

                print("grid_pos:", self.grid_pos,  # Debug
                        "goal_tile:", next_tile,
                        "angle_dif:", angle_dif)

                if abs(angle_dif) <= MIN_ANGLE_DIF:
                    self.tank.stop_turning()
                    break
                else:
                    if angle_dif > 0:
                        self.tank.turn_left()
                    elif angle_dif < 0:
                        self.tank.turn_right()
                self.tank.stop_moving()
                print("dog")  # Debug
                yield

            print("wolwolo")  # Debug
            self.tank.stop_turning()
            print("DODODDO")  # Debug
            self.tank.accelerate()
            print("LLLL")  # Debug

            while True:
                to_goal = goal_position - self.tank.body.position
                if to_goal.length < 0.1:
                    self.tank.stop_moving()
                    self.update_grid_pos()
                    break

                yield

    def find_shortest_path(self):
        """ A simple Breadth First Search using integer coordinates as our nodes.
            Edges are calculated as we go, using an external function.
        """
        start = self.grid_pos
        target = self.get_target_tile()

        if start == target:
            return deque()

        queue = deque()
        queue.append((start, [start]))

        visited = set()
        visited.add(start)

        shortest_path = None

        while queue:
            node, path = queue.popleft()

            if node == target:
                shortest_path = path
                break

            for neighbor in self.get_tile_neighbors(node):
                if neighbor not in visited:
                    visited.add(neighbor)
                    new_path = path + [neighbor]
                    queue.append((neighbor, new_path))

        if shortest_path is None:
            return deque()

        shortest_path = shortest_path[1:]
        if shortest_path is None:  # Debug
            print("Ingen path:", start, "→", target)
            return deque()
        print("Path hittad:", shortest_path)
        return deque(shortest_path)

    def get_target_tile(self):
        """ Returns position of the flag if we don't have it. If we do have the flag,
            return the position of our home base.
        """
        if self.tank.flag is not None:
            x, y = self.tank.start_position
        else:
            self.get_flag()  # Ensure that we have initialized it.
            x, y = self.flag.x, self.flag.y
        return Vec2d(int(x), int(y))

    def get_flag(self):
        """ This has to be called to get the flag, since we don't know
            where it is when the Ai object is initialized.
        """
        if self.flag is None:
            # Find the flag in the game objects list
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

    def get_tile_neighbors(self, coord_vec):
        """ Returns all bordering grid squares of the input coordinate.
            A bordering square is only considered accessible if it is grass
            or a wooden box.
        """
        x, y = int(coord_vec.x,), int(coord_vec.y)
        neigh = [pymunk.Vec2d(x + 1, y),
                 pymunk.Vec2d(x - 1, y),
                 pymunk.Vec2d(x, y + 1),
                 pymunk.Vec2d(x, y - 1)
                 ]

        return [n for n in neigh if self.filter_tile_neighbors(n)]

    def filter_tile_neighbors(self, coord):
        """ Used to filter the tile to check if it is a neighbor of the tank.
        """
        x, y = int(coord.x), int(coord.y)

        if x < 0 or x > self.max_x or y < 0 or y > self.max_y:
            return False

        tile = self.currentmap.boxAt(x, y)

        return tile == 0
