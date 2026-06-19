# Functions -- Cookies
# Author: Sarah Wang
# 1 April 2026
import random
import turtle

wn = turtle.Screen()  # Set up the window and its attributes
wn.bgcolor("cadetblue1")

# set up our turtle
t = turtle.Turtle()
t.color("goldenrod4")
t.fillcolor("lightgoldenrod")

# draw the outline of the cookie
t.pu()
t.goto(-5, -30)
t.pd()
t.begin_fill()
t.circle(30)
t.end_fill()

# middle chocolate chip
t.fillcolor("goldenrod4")
t.pu()
t.goto(0, 0)
t.stamp()

# top left
t.goto(-10, 10)
t.stamp()

# bottom left
t.goto(-10, -10)
t.stamp()

# bottom right
t.goto(10, -10)
t.stamp()

# top right
t.goto(10, 10)
t.stamp()

t.pd()


def add(a, b):
    return a + b


result = add(3, 4)
print(result)


def draw_cookie(x: int, y: int):
    """draws a cookie at x, y

    Params:
        x - x-coordinate of the middle of the cookie
        y - y-coordinate of the middle of the cookie
    """

    t.fillcolor("lightgoldenrod")
    t.pu()
    t.goto(x - 5, y - 30)
    t.pd()
    t.begin_fill()
    t.circle(30)
    t.end_fill()

    t.fillcolor("goldenrod4")

    # choco chips
    t.pu()
    t.goto(x, y)
    t.stamp()

    # top left
    t.goto(x - 10, y + 10)
    t.stamp()

    # bottom left
    t.goto(x - 10, y - 10)
    t.stamp()

    # bottom right
    t.goto(x + 10, y - 10)
    t.stamp()

    # top right
    t.goto(x + 10, y + 10)
    t.stamp()


# for i in range(20):
#     draw_cookie(random.randint(-500, 500), random.randint(-500, 500))


wn.exitonclick()
