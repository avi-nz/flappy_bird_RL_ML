class Pipe:

    SPEED = 3
    WIDTH = 60
    GAP_SIZE = 150

    def __init__(self, x_pos, gap_y):

        self.x_pos = x_pos
        self.gap_y = gap_y

        self.passed = False

    def update(self):
        self.x_pos -= self.SPEED