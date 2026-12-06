import math   # math module is used to calculate advanced mathematical operations like
              # square root, logarithm, etc.

class Calculator:
    @staticmethod
    def add(x, y):
        return x + y

    @staticmethod
    def subtract(x, y):
        return x - y

    @staticmethod
    def multiply(x, y):
        return x * y

    @staticmethod
    def divide(x, y):
        if y == 0:
            return "Cannot divide by zero"
        return x / y

    @staticmethod
    def exponent(x, y):
        return x ** y

    @staticmethod
    def percentage(x, y):
        return (x * y) / 100

    @staticmethod
    def square_root(x):
        if x < 0:
            return "Cannot calculate square root of a negative number"
        return math.sqrt(x)


while True:
    operator = input("Operation (+, -, *, /, %, √, **): ")

    x = float(input("Enter first number: "))

    if operator == "√":
        print(Calculator.square_root(x))
    else:
        y = float(input("Enter second number: "))

        if operator == "+":
            print(Calculator.add(x, y))
        elif operator == "-":
            print(Calculator.subtract(x, y))
        elif operator == "*":
            print(Calculator.multiply(x, y))
        elif operator == "/":
            print(Calculator.divide(x, y))
        elif operator == "**":
            print(Calculator.exponent(x, y))
        elif operator == "%":
            print(Calculator.percentage(x, y))
        else:
            print("This operation is not available in the calculator.")

    contin = input("Do you want to calculate again? (yes/no): ").lower() # lower() method is used to convert the input to lowercase
                                                                         # so that the user can enter "Yes", "YES", or "yes" and it will be treated the same way
                                                                         
    if contin == "no":
        break