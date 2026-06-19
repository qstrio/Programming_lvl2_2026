# Atomic Drawing
# sarah wang
# march 31 2026

import random
import turtle

wn = turtle.Screen()  # Set up the window and its attributes
wn.bgcolor("lightblue")

# set up our turtle
t = turtle.Turtle()


def draw_star(size, x, y):
    t.color("white")
    t.fillcolor("white")
    t.pu()
    t.goto(x, y)
    t.pd()

    t.begin_fill()

    for i in range(5):
        t.forward(size)
        t.right(144)
        t.forward(size)
        t.left(72)

    t.end_fill()


for i in range(20):
    draw_star(
        random.randint(5, 75), random.randint(-500, 500), random.randint(-500, 500)
    )


wn.exitonclick()
