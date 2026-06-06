# from turtle import Turtle, Screen
# from random import Random
#
#
# r = Random()
# timmy_the_turtle = Turtle()
# screen = Screen()
#
# screen.colormode(255)
# timmy_the_turtle.colormode(255)
# timmy_the_turtle.shape("turtle")
# timmy_the_turtle.color("red")
#
# for _ in range(4):
#     timmy_the_turtle.forward(100)
#     timmy_the_turtle.right(90)
import turtle
# for _ in range(4):
#     for _ in range(10):
#         timmy_the_turtle.forward(10)
#         timmy_the_turtle.penup()
#         timmy_the_turtle.forward(10)
#         timmy_the_turtle.pendown()
#     timmy_the_turtle.right(90)

# colors = ["aquamarine", "teal", "pale green", "olive drab", "medium sea green", "goldenrod"]
# for i in range(3, 11):
#     angle = 360 / i
#     shape_color = r.choice(colors)
#     for _ in range(i):
#         timmy_the_turtle.color(shape_color)
#         timmy_the_turtle.forward(100)
#         timmy_the_turtle.right(angle)

# Random Walk

# directions = [0, 90, 180, 270]
# timmy_the_turtle.pensize(15)
# timmy_the_turtle.speed("fastest")
#
# def random_colour():
#     red = r.randint(0, 255)
#     green = r.randint(0, 255)
#     blue = r.randint(0, 255)
#     random_color = (red, green, blue)
#     return random_color
#
# for _ in range(500):
#     timmy_the_turtle.color(random_colour())
#     timmy_the_turtle.forward(30)
#     timmy_the_turtle.setheading(r.choice(directions))

# Draw Spirograph

# def random_colour():
#     red = r.randint(0, 255)
#     green = r.randint(0, 255)
#     blue = r.randint(0, 255)
#     random_color = (red, green, blue)
#     return random_color
#
# timmy_the_turtle.speed("fastest")
#
# for _ in range(100):
#     timmy_the_turtle.color(random_colour())
#     timmy_the_turtle.circle(100)
#     current_position = timmy_the_turtle.heading()
#     timmy_the_turtle.setheading(current_position + 10)

# Extract color from the image
# import turtle as turtle_module
# import colorgram
#
# screen = turtle_module.Screen()
#
# colors = colorgram.extract("images.jpeg", 30)
# color_list = []
# for color in colors:
#     r = color.rgb[0]
#     g = color.rgb[1]
#     b = color.rgb[2]
#     color_rgb = (r, g, b)
#     color_list.append(color_rgb)

# Generate the dots in turtle graphics using the random colors
import turtle as turtle_module
import random

screen = turtle_module.Screen()
screen.colormode(255)
turtle_module.penup()
turtle_module.hideturtle()

color_list = [(245, 239, 228), (236, 240, 247), (248, 238, 244), (235, 246, 241), (196, 158, 124), (64, 95, 125), (142, 87, 62), (139, 162, 184), (216, 209, 128), (184, 147, 159), (23, 36, 54), (122, 78, 93), (138, 179, 153), (46, 23, 16), (68, 114, 84), (54, 23, 34), (130, 25, 39), (20, 38, 29), (169, 156, 50), (188, 98, 85), (220, 174, 188), (125, 34, 25), (173, 99, 116), (226, 176, 168), (46, 59, 96), (163, 209, 179), (79, 156, 109), (113, 122, 157), (180, 187, 214), (31, 86, 62)]

turtle_module.setheading(225)
turtle_module.forward(300)
turtle_module.setheading(0)
number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    turtle_module.dot(20, random.choice(color_list))
    turtle_module.forward(50)

    if dot_count % 10 == 0:
        turtle_module.setheading(90)
        turtle_module.forward(50)
        turtle_module.setheading(180)
        turtle_module.forward(500)
        turtle_module.setheading(0)






screen.exitonclick()