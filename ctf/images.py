""" Graphics assests for the game
"""

import pygame
import os

main_dir = os.path.split(os.path.abspath(__file__))[0]

TILE_SIZE = 40  # Define the default size of tiles

def load_image(file):
    """ Load an image from the data directory. """
    file = os.path.join(main_dir, 'data', file)
    try:
        surface = pygame.image.load(file)
    except pygame.error:
        raise SystemExit('Could not load image "%s" %s' % (file, pygame.get_error()))
    return surface.convert_alpha()

def image_rescale(img, obj):
    scales = {
        "normal" : (TILE_SIZE, TILE_SIZE),
        "flag" : (40, 50),
        "bullet" : (25, 25),
        "tanks" : (30, 30),
        "bases" : (20, 20)
    }
    return pygame.transform.scale(img, scales[obj])

explosion = load_image('explosion.png')  # Image of an explosion

desert = load_image('desert.png')  # Image of a desert tile
desert = pygame.transform.scale(desert, (40, 40))

rockbox = load_image('rockbox.png')  # Image of a rock box (wall)
rockbox = pygame.transform.scale(rockbox, (40, 40))

metalbox = load_image('metalbox.png')  # Image of a metal box
metalbox = pygame.transform.scale(metalbox, (40, 40))

woodbox = load_image('woodbox.png')  # Image of a wood box
woodbox = pygame.transform.scale(woodbox, (40, 40))

flag = load_image('flag.png')  # Image of flag
flag = pygame.transform.scale(flag, (40, 50))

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

BASE_SIZE = (20, 20)
bases = [pygame.transform.smoothscale(b, BASE_SIZE) for b in bases_orig]


