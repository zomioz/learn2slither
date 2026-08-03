def up(head):
    if head.head.direction != "down":
        head.head.direction = "up"
        head.head.setheading(90)


def down(head):
    if head.head.direction != "up":
        head.head.direction = "down"
        head.head.setheading(270)


def left(head):
    if head.head.direction != "right":
        head.head.direction = "left"
        head.head.setheading(180)


def right(head):
    if head.head.direction != "left":
        head.head.direction = "right"
        head.head.setheading(0)

def move(head):
    previous_row = head.row
    previous_col = head.col
    next_row = head.row
    next_col = head.col

    if head.head.direction == "up":
        next_row -= 1
    elif head.head.direction == "down":
        next_row += 1
    elif head.head.direction == "left":
        next_col -= 1
    elif head.head.direction == "right":
        next_col += 1

    if 0 <= next_row < head.board_size and 0 <= next_col < head.board_size:
        head.set_grid_position(next_row, next_col)
        head.update_body_positions(previous_row, previous_col)