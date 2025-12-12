"""Graphics assests for the game"""

import os

import pygame

main_dir = os.path.split(os.path.abspath(__file__))[0]

TILE_SIZE = 70  # Define the default size of tiles


# ----------------------------- HELP FUNCTIONS ------------------------------
def load_image(file):
    """Load an image from the data directory."""
    file = os.path.join(main_dir, "data", file)
    try:
        surface = pygame.image.load(file)
    except pygame.error:
        raise SystemExit(
            'Could not load image "%s" %s' % (file, pygame.get_error())
        )
    return surface.convert_alpha()


def image_rescale(img, obj):
    scales = {
        "normal": (1, 1),
        "flag": (1, 1),
        "bullet": (1 / 8, 1 / 8),
        "tanks": (1.05, 1.05),
        "bases": (0.52, 0.52),
        "trail": (0.52, 0.4),
        "explosion": (1.25, 1.25),
        "small_hit": (0.5, 0.52),
        "broken_box": (1, 1),
    }
    return pygame.transform.scale(
        img, tuple(TILE_SIZE * v for v in scales[obj])
    )


# ------------------------------- LOAD IMAGES --------------------------------


explosion = load_image("explosion.png")  # Image of an explosion
desert = load_image("desert.png")  # Image of a desert tile
rockbox = load_image("rockbox.png")  # Image of a rock box (wall)
metalbox = load_image("metalbox.png")  # Image of a metal box
woodbox = load_image("woodbox.png")  # Image of a wood box
flag = load_image("flag.png")  # Image of flag
bullet = load_image("bullet2.png")
trail_bullet = load_image("bullet_trail.png")
broken_box = load_image("broken_box.png")
exploded_box = load_image("exploded_box.png")
tank_hit = load_image("tank_hit.png")

# List of image of tanks of different colors (original size, e.g. 256x256)
tanks_orig = [
    load_image("tank_usa.png"),
    load_image("tank_russia.png"),
    load_image("tank_germany.png"),
    load_image("tank_brazil.png"),
    load_image("tank_israel.png"),
    load_image("tank_south_korea.png"),
]

# List of image of bases corresponding to the color of each tank
bases_orig = [
    load_image("base_usa.png"),
    load_image("base_russia.png"),
    load_image("base_germany.png"),
    load_image("base_brazil.png"),
    load_image("base_israel.png"),
    load_image("base_south_korea.png"),
]


# ---------------------------- RESCALE IMAGES --------------------------------
desert = image_rescale(desert, "normal")
rockbox = image_rescale(rockbox, "normal")
metalbox = image_rescale(metalbox, "normal")
woodbox = image_rescale(woodbox, "normal")
flag = image_rescale(flag, "flag")
explosion = image_rescale(explosion, "explosion")
broken_box = image_rescale(broken_box, "broken_box")
exploded_box = image_rescale(exploded_box, "normal")

tank_hit = image_rescale(tank_hit, "small_hit")

bullet = image_rescale(bullet, "bullet")
bullet = pygame.transform.rotate(bullet, 135)

trail_bullet = image_rescale(trail_bullet, "trail")
trail_bullet = pygame.transform.rotate(trail_bullet, -90)

# Scale tanks to 30x30 for use in game
tanks = [image_rescale(t, "tanks") for t in tanks_orig]

# Scale bases to 20x20 for use in game
bases = [image_rescale(b, "bases") for b in bases_orig]
