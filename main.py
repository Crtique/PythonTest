# Adding function
def add(a, b):
    return a + b
# Subtraction Function
def sub(a, b):
    return a - b
# Division Function non remainder
def div(a, b):
    return a / b
# Division Function with remainder
def div_remain(a, b):
    return a // b
# Multiplication Function
def mult(a, b):
    return a * b
# Modulos Function
def mod(a, b):
    return a % b
while True:
    try:
        print("Which one would you like to do?\n"
            "1: Add\n"
            "2: Subtract\n"
            "3: Divide#1\n"
            "4: Divide#2\n"
            "5: Multiply\n"
            "6: Modulos\n")

        select = int(input(": "))

        a = int(input("Number 1: "))
        b = int(input("Number 2: "))

        match select:
            case 1:
                print("Answer:", add(a, b))
            case 2:
                print("Answer:", sub(a, b))
            case 3:
                print("Answer:", div(a, b))
            case 4:
                print("Answer:", div_remain(a, b))
            case 5:
                print("Answer:", mult(a, b))
            case 6:
                print("Answer:", mod(a, b))
            case _:
                print("Wrong Input :/. Please enter a number from 1-6. \n")
    except ValueError:
        print("Pease Enter INTIGERS Only. \n")