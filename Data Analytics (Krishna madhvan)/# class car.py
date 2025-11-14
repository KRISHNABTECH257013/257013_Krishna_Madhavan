# class
class Car:
    def __init__(self, brand, colour):
        self.brand = brand      # attribute
        self.colour = colour    # attribute

    def drive(self):            # method
        print(f"{self.colour} {self.brand} is driving car")

# object
car1 = Car("bmw", "black")
car2 = Car("tesla", "white")

car1.drive()
car2.drive()
