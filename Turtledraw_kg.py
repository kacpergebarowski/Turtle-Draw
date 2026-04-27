# TurtleDraw_kg.py

import turtle
import math

# Set up the screen
screen = turtle.Screen()
screen.setup(450, 450)

# Set up the turtle
pen = turtle.Turtle()
pen.speed(0)

# Ask user for input file name
file_name = input("Enter the input file name: ")

# Open the file
input_file = open(file_name, "r")

first_point = True
pen_is_up = True
total_distance = 0

last_x = 0
last_y = 0

# Read the file line by line
for line in input_file:
    line = line.strip()
    parts = line.split()

    if parts[0] == "stop":
        pen.penup()
        pen_is_up = True
    else:
        color = parts[0]
        x = int(parts[1])
        y = int(parts[2])

        pen.color(color)

        if first_point or pen_is_up:
            pen.penup()
            pen.goto(x, y)
            pen.pendown()
            first_point = False
            pen_is_up = False
        else:
            distance = math.sqrt((x - last_x) ** 2 + (y - last_y) ** 2)
            total_distance = total_distance + distance
            pen.goto(x, y)

        last_x = x
        last_y = y

# Close the file
input_file.close()

# Print total distance on the screen
pen.penup()
pen.goto(35, -175)
pen.color("blue")
pen.write("Total distance marked = " + str(round(total_distance, 2)), font=("Arial", 10, "normal"))

# Wait before closing
input("Press enter to close the window.")