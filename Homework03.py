# This Program is the third assignment in the CS121P.2 Course in FA2024
# This program should prompt the user to input an angle value and a range value.
# The program should then draw a a figure using the turtle.

# The following lines import the turtle library and define the turtle.
import turtle
wn = turtle.Screen()
colors = ["white", "black"]
wn.bgcolor("white")
bill = turtle.Turtle()
bill.shape("arrow")

# User prompts for the angle and range for the turtle
user_angle = int(input("Enter int angle: "))
user_range = int(input("Enter int range: "))

# Initial travel distance for turtle
length = 1

# For loop using the user inputs
for size in range(user_range):
    bill.pencolor(colors[size%2])
    bill.forward(length)
    bill.left(user_angle)
    # Travel Distance grows by one for each iteration of the loop
    length = length + 1

# Exit on click
wn.exitonclick()


