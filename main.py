from define import Screen, Head
from movement import move, up, down, left, right
from PIL import Image
import numpy as np
import turtle as t
import time


frame_delay_ms = 16
move_delay_ms = 180
run = True
head = None
board_size = 10
cell_size = 100
game_map = [[0 for _ in range(board_size)] for _ in range(board_size)]

def draw_pic(x, y, image_path):
        A=Image.open(image_path)
        c, l = A.size
        A=np.array(A)

        for i in range(l):
            t.penup()
            t.goto(x,y+l-i)
            t.pendown()

            for j in range(c):
                t.color(A[i,j,0]/255,A[i,j,1]/255,A[i,j,2]/255)
                t.forward(1)

def draw_grid():
    """Draw a simple 10x10 grid."""
    grid = t.Turtle()
    grid.hideturtle()
    grid.speed(0)

    x = -(board_size * cell_size // 2)
    for _ in range(board_size):
        grid.penup()
        grid.goto(x, board_size * cell_size // 2)
        grid.pendown()
        grid.goto(x, -(board_size * cell_size // 2))
        x += cell_size

    y = -(board_size * cell_size // 2)
    for _ in range(board_size):
        grid.penup()
        grid.goto(board_size * cell_size // 2, y)
        grid.pendown()
        grid.goto(-(board_size * cell_size // 2), y)
        y += cell_size


def clear_map():
    for row in range(board_size):
        for col in range(board_size):
            game_map[row][col] = 0


def update_map():
    clear_map()
    for body_row, body_col in head.body_positions:
        if 0 <= body_row < board_size and 0 <= body_col < board_size:
            game_map[body_row][body_col] = 2
    game_map[head.row][head.col] = 1


def main():
    global head, run

    screen = Screen("Snake Game", "#FFFFFF", 1000, 1000)
    sc = screen.screen

    draw_grid()
    head = Head("circle", "green", 5, 5, "stop", cell_size=cell_size, board_size=board_size, body_length=2)
    update_map()

    sc.listen()
    sc.onkeypress(lambda: up(head), "Up")
    sc.onkeypress(lambda: down(head), "Down")
    sc.onkeypress(lambda: left(head), "Left")
    sc.onkeypress(lambda: right(head), "Right")

    last_move_time = time.perf_counter()


    draw_pic(0,0,"image/red_apple.png")
    def game_loop():
        global run
        nonlocal last_move_time

        if not run:
            return

        try:
            sc.update()
            now = time.perf_counter()

            if (now - last_move_time) * 1000 >= move_delay_ms:
                move(head)
                update_map()
                last_move_time = now
        except t.Terminator:
            run = False
            return

        sc.ontimer(game_loop, frame_delay_ms)

    game_loop()
    sc.mainloop()


if __name__ == "__main__":
    main()
