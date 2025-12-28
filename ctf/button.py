class Button:
    """ Simple clickable button used in menus.
    """

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def mouse_within(self, mouse):
        """ Simple clickable button used in menus.
        """
        return (self.x <= mouse[0] <= self.x + self.width and self.y <= mouse[1] <= self.y + self.height)
