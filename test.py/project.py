'''Function Calculator
Build a calculator that uses a separate function for each operation. The user picks an operation and enters two numbers. Your program handles invalid input and division by zero without crashing.'''
'''What you need to use
------------------------------------------------------------------------
1.  def and return     →  define 4 functions: add, subtract, multiply, divide
2.  try/except         →  catch ZeroDivisionError and ValueError without crashing
3.  float(input())     →  to read numbers from the user
4.  return values      →  each function must return the correct result'''

def add (a,b):
    return a + b
def subtract (a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b

try:
    choice= input("Choose +,-,*,/")
    num1= float(input("Number 1:"))
    num2= float(input("Number 2:"))

    if choice=="+":
        print(add(num1,num2))
    elif choice=="-":
        print(subtract(num1,num2))
    elif choice=="*":
        print(multiply(num1,num2))
    elif choice=="/":
        print(divide(num1,num2))

except ValueError:
    print("Numbers only")
except ZeroDivisionError:
    print("Cannot divide by 0")