import turtle
from turtle import Screen
import pandas

screen = Screen()
screen.title("U.S. States")
screen.setup(width=800, height=600)
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
all_states = data.state.to_list()
guessed_states = []

while len(guessed_states) < 50:
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 State Correct", prompt="What's another state name?")
    state_name = answer_state.title()
    if state_name == 'Exit':
        missing_states = [state for state in all_states if state not in guessed_states]
        # for state in all_states:
        #     if state not in guessed_states:
        #         missing_states.append(state)

        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("state_to_learn.csv")
        break

    if state_name in all_states:
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == state_name]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(state_data.state.item(), font=("Arial", 8, "normal"))
        guessed_states.append(state_name)

# screen.exitonclick()`