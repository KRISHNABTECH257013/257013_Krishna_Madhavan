class Calculator:
    # Constructor (optional)
    def __init__(self):
        print("Calculator is ready to use!")

    # Addition
    def add(self, a, b):
        return a + b

    # Subtraction
    def subtract(self, a, b):
        return a - b

    # Multiplication
    def multiply(self, a, b):
        return a * b

    # Division
    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero!"
        return a / b

    # Power
    def power(self, a, b):
        return a ** b


# --- Using the Calculator class ---
calc = Calculator()

print("Addition:", calc.add(10, 5))
print("Subtraction:", calc.subtract(10, 5))
print("Multiplication:", calc.multiply(10, 5))
print("Division:", calc.divide(10, 5))
print("Power:", calc.power(2, 3))
