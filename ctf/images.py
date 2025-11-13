""" Graphics assests for the game
"""

import pygame
import os

main_dir = os.path.split(os.path.abspath(__file__))[0]


def load_image(file):
    """ Load an image from the data directory. """
    file = os.path.join(main_dir, 'data', file)
    try:
        surface = pygame.image.load(file)
    except pygame.error:
        raise SystemExit('Could not load image "%s" %s' % (file, pygame.get_error()))
    return surface.convert_alpha()


TILE_SIZE = 40  # Define the default size of tiles

explosion = load_image('explosion.png')  # Image of an explosion

desert = load_image('desert.png')  # Image of a desert tile

rockbox = load_image('rockbox.png')  # Image of a rock box (wall)

metalbox = load_image('metalbox.png')  # Image of a metal box

woodbox = load_image('woodbox.png')  # Image of a wood box

flag = load_image('flag.png')  # Image of flag

bullet = load_image('bullet.png')
bullet = pygame.transform.scale(bullet, (25, 25))
bullet = pygame.transform.rotate(bullet, -90)

# List of image of tanks of different colors
# List of image of tanks of different colors (original size, e.g. 256x256)
tanks_orig = [load_image('tank_usa.png'), load_image('tank_russia.png'), load_image('tank_germany.png'),
         load_image('tank_brazil.png'), load_image('tank_yellow.png'), load_image('tank_orange.png')]

# List of image of bases corresponding to the color of each tank
bases_orig = [load_image('base_usa.png'), load_image('base_russia.png'), load_image('base_germany.png'),
         load_image('base_brazil.png'), load_image('base_yellow.png'), load_image('base_orange.png')]

# Scale tanks to 20x20 for use in game
TANK_SIZE = (30, 30)
tanks = [pygame.transform.smoothscale(t, TANK_SIZE) for t in tanks_orig]

BASE_SIZE = (15, 15)
bases = [pygame.transform.smoothscale(b, BASE_SIZE) for b in bases_orig]


