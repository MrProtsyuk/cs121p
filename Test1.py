import turtle
import random

# Generates a random color based on the values given in the pdf, taking into account if the value is black, runs again if so
def random_color():
    color_value_list = [0.0, 0.125, 0.25, 0.375, 0.5]
    background_red = random.choice(color_value_list)
    background_green = random.choice(color_value_list)
    background_blue = random.choice(color_value_list)
    if (background_red + background_green + background_blue == 0.0):
        random_color()
    else:
        print("Random background color is: (", background_red, ",",
            background_green, ",", background_blue, ")")
        return background_red, background_green, background_blue

# Draws the desired polygon of the user using simple math
def draw_polygon(t, s, e):
    for j in range(s):
        t.forward(e)
        t.left(360/s)
            
# Rotates said desired polygon of the user
def draw_rotational_polygons(m, rotation, sides, edge):
    m.pensize(5)
    m.color(1,1,1)
    for i in range(rotation):
        draw_polygon(m, sides, edge)
        m.left(360/rotation)

    m.pensize(1)
    m.color(0,0,0)
    for i in range(rotation):
        draw_polygon(m, sides, edge)
        m.left(360/rotation)


# Main function, creating turtle, taking in user input, calling random color function and rotational polygon function
def main():
    wn = turtle.Screen()
    murtle = turtle.Turtle()
    murtle.hideturtle() 
    murtle.speed(0)
    wn.bgcolor(random_color())
    newEdge = True
    rotational_copies = int(input("Enter rotational copies: "))
    sides_per_polygon = int(input("Enter sides_per_polygon per polygon: "))
    edge_pixel_length = int(input("Enter edge pixel length: "))
    # loop to create the half size polygons
    while newEdge:
        if edge_pixel_length > 2:
            draw_rotational_polygons(murtle, rotational_copies, sides_per_polygon, edge_pixel_length)
            edge_pixel_length = edge_pixel_length/2
        else:
            newEdge = False
    print("Click turtle screen to exit...")
    wn.exitonclick()
main()



