import random
from art import logo

nums = []
for i in range(1, 101):
    nums.append(i)

number = random.choice(nums)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 to 100")
print(f"You'r number is {number}")

level = input("Choose a difficulty. Type 'easy' or 'hard': ")
is_game_on = True
remaning_level = 10 if level == "easy" else 5

while is_game_on:
    print(f"You have {remaning_level} attempts remaining to guess the number.")
    guess_num = int(input("Make a guess: "))

    if guess_num > number:
        remaning_level -= 1
        print("Too high!")
    elif guess_num < number:
        remaning_level -= 1
        print("Too low!")
    else:
        print(f"You got it! The answer was {number}")


    if remaning_level == 0:
        is_game_on = False
        print("You've run out of guesses. Refresh the page to run again")

