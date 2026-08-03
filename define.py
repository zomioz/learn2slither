import turtle as t

class Screen():

    '''A class for the game screen'''

    def __init__(self, title: str, bg_color: str, sc_width: int, sc_height: int):
        self.screen = t.Screen()
        self.screen.title(title)
        self.screen.bgcolor(bg_color)
        self.screen.setup(width=sc_width, height=sc_height)
        self.screen.tracer(0)


class Head():

    '''A class for representing the Snake Head'''

    def __init__(self, h_shape: str, h_color: str, row_position: int, col_position: int, h_direction: str, cell_size: int = 100, board_size: int = 10, body_length: int = 2, body_color: str = "orange"):
        self.head = t.Turtle()
        self.head.shape(h_shape)
        self.head.color(h_color)
        self.head.penup()
        self.row = row_position
        self.col = col_position
        self.cell_size = cell_size
        self.board_size = board_size
        self.head.direction = h_direction
        self.body_length = body_length
        self.body_color = body_color
        self.body_segments = []
        self.body_positions = self.create_initial_body_positions()
        self.create_body_segments()
        self.sync_position()
        self.sync_body()

    def create_initial_body_positions(self):
        positions = []

        for offset in range(1, self.body_length + 1):
            if self.head.direction == "up":
                row = min(self.board_size - 1, self.row + offset)
                col = self.col
            elif self.head.direction == "down":
                row = max(0, self.row - offset)
                col = self.col
            elif self.head.direction == "left":
                row = self.row
                col = min(self.board_size - 1, self.col + offset)
            else:
                row = self.row
                col = max(0, self.col - offset)

            positions.append((row, col))

        return positions

    def create_body_segments(self):
        for _ in range(self.body_length):
            segment = t.Turtle()
            segment.shape("circle")
            segment.color(self.body_color)
            segment.penup()
            self.body_segments.append(segment)

    def grid_to_screen(self, row: int, col: int):
        half_size = self.board_size * self.cell_size // 2
        x = -half_size + self.cell_size // 2 + (col * self.cell_size)
        y = half_size - self.cell_size // 2 - (row * self.cell_size)
        return x, y

    def sync_position(self):
        x, y = self.grid_to_screen(self.row, self.col)
        self.head.goto(x, y)

    def set_grid_position(self, row: int, col: int):
        self.row = row
        self.col = col
        self.sync_position()

    def update_body_positions(self, previous_row: int, previous_col: int):
        self.body_positions.insert(0, (previous_row, previous_col))
        self.body_positions = self.body_positions[: self.body_length]
        self.sync_body()

    def sync_body(self):
        for index, segment in enumerate(self.body_segments):
            if index < len(self.body_positions):
                row, col = self.body_positions[index]
                x, y = self.grid_to_screen(row, col)
                segment.goto(x, y)


