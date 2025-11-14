class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# Taking input from user
l = float(input("Enter length: "))
w = float(input("Enter width: "))

# Creating a Rectangle object
rect = Rectangle(l, w)

# Printing the area
print("Area of rectangle:", rect.area())
