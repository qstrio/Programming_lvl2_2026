# recursion
# author: sarah
# 9 april

import turtle

wn = turtle.Screen()
wn.bgcolor("lightblue")
wn.title("Beautiful Tree")

b = turtle.Turtle()
b.color("brown")
b.pensize(7)
b.speed(0)

# draw trees using recursion


def draw_tree(level: int, length: float):
    """Draws a tree of given level and length recursively.

    Params:
        level - 0 is a leaf, 1 a simple tree, etc.
        length: primary branch length"""
    if level > 0:
        # forward length pixels
        b.forward(length)
        # left 67 degrees and draw a smaller tree
        b.left(180)
        draw_tree(level - 1, length / 1.25)
        # right 134 degrees and []
        for i in range(6):
            b.right(60)
            draw_tree(level - 1, length / 1.25)
        # left 67 degrees
        b.left(180)
        # backward length pixels
        b.backward(length)
    else:
        b.color("green")
        b.stamp()
        b.color("brown")


# set up the turtle
"""
b.left(90)
b.pu()
b.backward(40)
b.pd()
b.shape("triangle")
draw_tree(4, 100)

b.left(90)

"""


def draw_fractal(level: int, length: float):
    """draw a Koch curve of given level and length"""
    # if the level is 0, draw a line of length.
    # TODO: the recursive case
    if level == 0:
        b.forward(length)
    else:
        for i in range(6):
            draw_fractal(level - 1, length / 3)
            b.left(30)
        b.right(180)


def draw_koch_snowflake(level, length):
    """draw a koch snowflake of given level and length."""
    for i in range(3):
        draw_fractal(level, length)
        b.right(120)


def draw_pattern(level, length):
    if level == 0:
        b.forward(length)
    else:
        for i in range(6):
            draw_fractal(level - 1, length / 3)
            b.left(30)
        b.right(180)


b.color("black")
b.speed(0)
# Set up the turtle
b.color("black")
b.pensize(1)

b.left(90)
b.pu()
b.backward(200)
b.pd()
b.shape("triangle")

b.pu()
b.home()
b.goto(300, 200)
b.pd()

# draw_fractal(3, 500)
draw_pattern(4, 300)
b.right(180)
draw_pattern(4, 300)

wn.exitonclick()
