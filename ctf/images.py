"""Graphics assets for the game."""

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
    if pygame.display.get_surface() is not None:
        return surface.convert_alpha()
    return surface


def image_rescale(img, obj: str):
    """Reescaling of images based on TILE_SIZE.

    Args:
        img (_type_): image that will be rescaled.
        obj (str): object name to match rescaling size. "normal" keeps¨
        TILE_SIZE scale.

    Returns:
        Rescaled image.
    """
    scales = {
        "normal": (1, 1),
        "flag": (1, 1),
        "bullet": (0.15, 0.15),
        "tanks": (1.05, 1.05),
        "bases": (0.52, 0.52),
        "trail": (0.52, 0.4),
        "explosion": (1.25, 1.25),
        "small_hit": (0.5, 0.52),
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
bullet = load_image("bullet2.png")  # Image of a bullet
trail_bullet = load_image("bullet_trail.png")  # Image of the bullet trail
broken_box = load_image("broken_box.png")  # Image of a broken box effect
box_explosion = load_image("exploded_box.png")  # Image of a explosion effect
tank_hit = load_image("tank_hit.png")  # Image of a tank hit effect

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
broken_box = image_rescale(broken_box, "normal")
box_explosion = image_rescale(box_explosion, "normal")

tank_hit = image_rescale(tank_hit, "small_hit")

bullet = image_rescale(bullet, "bullet")
bullet = pygame.transform.rotate(bullet, 135)

trail_bullet = image_rescale(trail_bullet, "trail")
trail_bullet = pygame.transform.rotate(trail_bullet, -90)

tanks = [image_rescale(t, "tanks") for t in tanks_orig]

bases = [image_rescale(b, "bases") for b in bases_orig]
