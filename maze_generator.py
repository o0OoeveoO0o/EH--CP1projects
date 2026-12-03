#EH ,p1 MAZE GENERATOR
import turtle
import random

ROWS = 8
COLS = 8
SIZE = 40


def setup_screen():
    scrin = turtle.Screen()
    scrin.bgcolor("white")
    scrin.tracer(0)

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()

    return scrin, pen


def carve_path(grid):
    row = 0
    cool = 0

    grid[row][cool] = 0

    while row < ROWS - 1 or cool < COLS - 1:

        if row == ROWS - 1:
            cool += 1

        elif cool == COLS - 1:
            row += 1

        else:
            if random.choice([True, False]):
                cool += 1
            else:
                row += 1

        grid[row][cool] = 0


def generate_maze():

    grid = []

    # Starts with all walls :P
    for row in range(ROWS):
        new_row = []

        for cool in range(COLS):
            new_row.append(1)

        grid.append(new_row)

    carve_path(grid)

    # MAKES extra paths :D
    for row in range(ROWS):
        for cool in range(COLS):

            if grid[row][cool] != 0:

                if random.randint(1, 100) > 35:
                    grid[row][cool] = 0

    return grid


def draw_square(pen, x, y, color):

    pen.goto(x, y)
    pen.color("black", color)

    pen.begin_fill()

    for side in range(4):
        pen.pendown()
        pen.forward(SIZE)
        pen.right(90)

    pen.end_fill()
    pen.penup()


def draw_maze(pen, grid):

    start_x = -160
    start_y = 160

    for row in range(ROWS):
        for col in range(COLS):

            x = start_x + col * SIZE
            y = start_y - row * SIZE

            if row == 0 and col == 0:
                color = "green"

            elif row == ROWS - 1 and col == COLS - 1:
                color = "red"

            elif grid[row][col] == 1:
                color = "black"

            else:
                color = "white"

            draw_square(pen, x, y, color)


def main():

    screen, pen = setup_screen()

    maze = generate_maze()

    draw_maze(pen, maze)

    screen.update()

    screen.mainloop()


main()

#thank u for the HINT :D
