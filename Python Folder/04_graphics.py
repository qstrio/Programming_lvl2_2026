# Python Graphics
# Author: Sarah
# March 30 2026

# Review Python rules and draw some cool things

import turtle

# Create a screen
window = turtle.Screen()

# Create a turtle object
leo = turtle.Turtle()

# Change the turle's colour (property)
leo.color("red")

# Have the turtle move around in a square
for i in range(4):
    leo.forward(50)
    leo.right(90)

leo.right(90)

leo.penup()

# move leo to the top left
leo.goto(-200, 200)

# draw another square
leo.color("blue")
leo.pendown()

for i in range(4):
    leo.forward(50)
    leo.right(90)

leo.penup()
# move leo to the top right
leo.goto(200, 200)

# draw another square
leo.color("purple")
leo.pendown()

for i in range(4):
    leo.forward(50)
    leo.right(90)

leo.penup()
# ove leo to the bottom left
leo.goto(-200, -200)

# draw another square
leo.color("green")
leo.pendown()

for i in range(4):
    leo.forward(50)
    leo.right(90)
leo.penup()
# move leo to the bottom right
leo.goto(200, -200)

# draw another square
leo.color("orange")
leo.pendown()

for i in range(4):
    leo.forward(50)
    leo.right(90)

turtle.done()
