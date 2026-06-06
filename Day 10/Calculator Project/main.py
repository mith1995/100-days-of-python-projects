def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

import art
print(art.logo)

first_number = float(input("What's the first number?:  "))
continue_calculation = True
while continue_calculation:
    print("""
    +
    -
    *
    /
    """)
    operation = input("Pick an operation: ")
    second_number = float(input("What's the next number?: "))

    operation_dictonary = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }

    calculator = operation_dictonary[operation](first_number, second_number)

    print(f"{first_number} {operation} {second_number} = {calculator}")

    restart = input(f"Type 'y' to continue calculating with {calculator}, or type 'n' to start a new calculation: ").lower()

    if restart == 'n':
        continue_calculation = False
    else:
        first_number = calculator