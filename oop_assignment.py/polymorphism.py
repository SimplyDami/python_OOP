class Car:
    def move(self):
        print("Driving")

class Plane:
    def move(self):
        print("Flying")

class Boat:
    def move(self):
        print("Sailing")
    
class Motorbike:
    def move(self):
        print("Running")


# Polymorphism in action
vehicles = [Car(), Plane(), Boat(), Motorbike()]

# Instead of looping, call them one by one:
vehicles[0].move()   # Car's move()
vehicles[1].move()   # Plane's move()
vehicles[2].move()   # Boat's move()
vehicles[3].move()   # Motorbike's move()