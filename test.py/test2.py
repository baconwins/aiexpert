def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    return num1 / num2

try:
    num1 = float(input("Number 1: "))
    num2 = float(input("Number 2: "))
    choice = input("Choose +, -, *, or /: ")

    if choice == "+":
        print(add(num1, num2))
    elif choice == "-":
        print(subtract(num1, num2))
    elif choice == "*":
        print(multiply(num1, num2))
    elif choice == "/":
        print(divide(num1, num2))
    else:
        print("Wrong symbol")

except ValueError:
    print("Numbers only!")
except ZeroDivisionError:
    print("Cannot divide by 0!")
