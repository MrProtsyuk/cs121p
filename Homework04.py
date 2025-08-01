# This Program is the fourth assignment in the CS121P.2 Course in FA2024
# This program should prompt the user to input values.
# The program should then draw a a figure using the turtle library.

import turtle
import random

# User input values
rotational_copies = int(input("Please enter rotational copies: "))
polygon_sides = int(input("Please enter sides per polygon: "))
pixel_length = int(input("Please enter edge pixel length: "))

# Generates random numbers between 0 and 0.25 for the background color
def randomNumber():
    x = random.random()
    x = x * 0.25
    return x

# Draw Shape Function: Finds polygon shape and loops over based on rotational copies given
def drawShape(t, sz):
    left_distance = 360/polygon_sides

    for i in range(polygon_sides):
        t.forward(sz)
        t.left(left_distance)
    
        
# Main Function: Creates turtle and loops drawShape function for needed rotational copies
def main():
    wn = turtle.Screen()
    wn.bgcolor(randomNumber(), randomNumber(), randomNumber())
    tim = turtle.Turtle()
    alex = turtle.Turtle()
    alex.pencolor("black")
    alex.pensize(2)
    tim.pencolor("white")
    tim.pensize(5)
    left_rotate = 360/rotational_copies
    for i in range(rotational_copies):
        drawShape(tim, pixel_length)
        drawShape(alex, pixel_length)
        tim.left(left_rotate)
        alex.left(left_rotate)

    wn.exitonclick()

main()