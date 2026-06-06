# from turtle import Turtle, Screen
#
# tim = Turtle()
# screen = Screen()
#
# def move_forward():
#     tim.forward(10)
#
# def move_backward():
#     tim.backward(10)
#
# def turn_left():
#     new_heading = tim.heading() + 10
#     tim.setheading(new_heading)
#
# def turn_right():
#     new_heading = tim.heading() - 10
#     tim.setheading(new_heading)
#
# def clear_screen():
#     tim.clear()
#     tim.penup()
#     tim.home()
#     tim.pendown()
#
#
# screen.listen()
# screen.onkeypress(key="w", fun=move_forward)
# screen.onkeypress(key="s", fun=move_backward)
# screen.onkeypress(key="a", fun=turn_left)
# screen.onkeypress(key="d", fun=turn_right)
# screen.onkeypress(key="c", fun=clear_screen)
#
#
#
# screen.exitonclick()


from turtle import Turtle, Screen
import random

screen = Screen()

screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-70, -40, -10, 20, 50, 80]
all_turtles = []

is_started = False

for i in range(len(colors)):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[i])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_positions[i])
    all_turtles.append(new_turtle)

if user_bet:
    is_started = True

while is_started:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_started = False
            if turtle.pencolor() == user_bet:
                print(f"You win! {turtle.pencolor()} turtle win the race!")
            else:
                print(f"You lose! {turtle.pencolor()} turtle win the race!")

        random_distance = random.randint(0, 10)
        turtle.forward(random_distance)


screen.exitonclick()