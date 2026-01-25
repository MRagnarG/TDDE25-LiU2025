import ai
import gameobjects
import pygame
import pymunk
from images import TILE_SIZE
from pygame.locals import (
    K_DOWN,
    K_ESCAPE,
    K_LEFT,
    K_RETURN,
    K_RIGHT,
    K_SPACE,
    K_UP,
    KEYDOWN,
    KEYUP,
    QUIT,
    K_a,
    K_d,
    K_s,
    K_w,
)
from tools import (
    collision_bullet_border,
    collision_bullet_box,
    collision_bullet_tank,
    create_borders,
    init_boxes,
    init_desert,
    init_tanks,
)


class Gamestate:
    FRAMERATE = 60
    FOG_COLOR = (0, 0, 0)

    def __init__(self, map0, players):
        # -- Initialise the physics engine
        self.space = pymunk.Space()
        self.space.gravity = (0.0, 0.0)
        self.space.damping = 0.05  # Adds friction to the ground for all objects

        self.current_map = map0

        self.players = players

        self.game_objects_list = []
        self.tanks_list = []
        self.bases_list = []
        self.ai_list = []

        # -- Resize the screen to the size of the current level
        self.screen = pygame.display.set_mode(self.current_map.rect().size)

        # Genereate the Background
        self.background = pygame.Surface(self.screen.get_size())
        self.fog_of_war = pygame.Surface(
            self.screen.get_size(), pygame.SRCALPHA
        )

        # -- Create the flag
        self.flag = gameobjects.Flag(
            self.current_map.flag_position[0],
            self.current_map.flag_position[1],
        )
        self.game_objects_list.append(self.flag)
        # Spawn game objects and in game physic borders
        create_borders(self.current_map, self.space)
        init_desert(self.current_map, self.background)
        init_boxes(self.current_map, self.game_objects_list, self.space)
        init_tanks(
            self.current_map, self.space, self.tanks_list, self.bases_list
        )

        for t in self.tanks_list[self.players:]:
            t.is_ai = True
            bot = ai.Ai(
                t,
                self.game_objects_list,
                self.tanks_list,
                self.space,
                self.current_map,
            )
            self.ai_list.append(bot)

        # Kollisionshanterare
        self.create_handlers()

        # Klocka
        self.clock = pygame.time.Clock()

    def create_handlers(self):
        """Start the collisionn handlers.
        """
        tank_handler = self.space.add_collision_handler(1, 2)
        box_handler = self.space.add_collision_handler(1, 3)
        border_handler = self.space.add_collision_handler(1, 4)
        box_handler.pre_solve = collision_bullet_box
        tank_handler.pre_solve = collision_bullet_tank
        border_handler.pre_solve = collision_bullet_border
        tank_handler.data["tanks_list"] = self.tanks_list
        tank_handler.data["game_objects_list"] = self.game_objects_list
        box_handler.data["game_objects_list"] = self.game_objects_list
        border_handler.data["game_objects_list"] = self.game_objects_list

    def update(self):
        """Updates objects physics on every tick.
        """
        for bot in self.ai_list:
            bot.decide()
        for base in self.bases_list:
            base.update()
        for tanks in self.tanks_list:
            tanks.update()
        for obj in self.game_objects_list:
            obj.update()
            obj.post_update()

        self.space.step(1 / self.FRAMERATE)

    def draw(self):
        """Updates the objects in screen at each tick.
        """
        self.screen.blit(self.background, (0, 0))

        for base in self.bases_list:
            base.update_screen(self.screen)

        for tanks in self.tanks_list:
            tanks.update_screen(self.screen)

        for obj in self.game_objects_list:
            obj.update_screen(self.screen)

        vision_radius = int(TILE_SIZE * 2)

        # Sätt Fog_Of_War helt svart.
        self.fog_of_war.fill((0, 0, 0, 250))

        # Fixar cirkel till varje spelare_tank.
        for tank in self.tanks_list:
            if not tank.is_player:
                continue

            vision_circle = pygame.Surface(
                (vision_radius * 2, vision_radius * 2), pygame.SRCALPHA
            )
            vision_circle.fill((0, 0, 0, 255))  # Bakgrunden på cirkelytan

            # Sätter cirkeln mörk-transparent (66)
            pygame.draw.circle(
                vision_circle,
                (0, 0, 0, 66),
                (vision_radius, vision_radius),
                vision_radius
            )

            tank_x = tank.body.position.x * TILE_SIZE
            tank_y = tank.body.position.y * TILE_SIZE

            # Lägg till Cirkeln på Fog Of War
            self.fog_of_war.blit(
                vision_circle,
                (tank_x - vision_radius, tank_y - vision_radius),
                special_flags=pygame.BLEND_RGBA_MIN
            )

        # Lägg till Fog of War på Screen
        self.screen.blit(self.fog_of_war, (0, 0))

        pygame.display.flip()

    def handle_events(self):
        """ Handle pressed keys.
        """
        pressed = pygame.key.get_pressed()
        tank1 = self.tanks_list[0]
        tank1.is_player = True
        if self.players == 2:

            tank2 = self.tanks_list[1]
            tank2.is_player = True

        if pressed[K_SPACE]:
            tank1.shoot(self.space, self.game_objects_list)
        if pressed[K_w]:
            tank1.accelerate()
        elif pressed[K_s]:
            tank1.decelerate()
        if pressed[K_a]:
            tank1.turn_left()
        elif pressed[K_d]:
            tank1.turn_right()

        if self.players == 2:
            if pressed[K_RETURN]:
                tank2.shoot(self.space, self.game_objects_list)
            if pressed[K_UP]:
                tank2.accelerate()
            elif pressed[K_DOWN]:
                tank2.decelerate()
            if pressed[K_LEFT]:
                tank2.turn_left()
            elif pressed[K_RIGHT]:
                tank2.turn_right()

        for event in pygame.event.get():
            if event.type == QUIT or (
                event.type == KEYDOWN and event.key == K_ESCAPE
            ):
                return False

            elif event.type == KEYUP and event.key in (K_w, K_s):
                tank1.stop_moving()
            elif event.type == KEYUP and event.key in (K_a, K_d):
                tank1.stop_turning()
            elif event.type == KEYUP and event.key in (K_UP, K_DOWN):
                tank2.stop_moving()
            elif event.type == KEYUP and event.key in (K_LEFT, K_RIGHT):
                tank2.stop_turning()

        return True

    def check_win(self):
        """Checks if a win condition is met.
        """
        for tank in self.tanks_list:
            tank.try_grab_flag(self.flag)
            tank.post_update()
            if tank.has_won():
                tank.score += 1
                return True

    def add_score(self, score_list):
        """Prints the score board based on wins.

        Args:
            score_list (list): List from previous scores

        Returns:
            list: List with updated score.
        """
        new_list = []
        for tank in self.tanks_list:
            new_list.append(tank.score)
        print([a + b for a, b in zip(new_list, score_list)])
        return [a + b for a, b in zip(new_list, score_list)]
