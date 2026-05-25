class Bird:

    GRAVITY = 0.5
    FLAP_STRENGTH = -15

    def __init__(self, x_pos, y_pos):

        self.x_pos = x_pos
        self.y_pos = y_pos

        self.velocity = 0

        self.width = 20
        self.height = 20

    def flap(self):
        self.velocity = self.FLAP_STRENGTH

    def update(self):
        self.velocity += self.GRAVITY
        self.y += self.velocity