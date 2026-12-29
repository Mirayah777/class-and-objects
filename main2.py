class Vehicle:
    def __init__(self,max_speed,milage ):

        self.max_speed = max_speed
        self.milage = milage

ob = Vehicle(240,10)

print("Vehicle' max speed",ob.max_speed)
print("Vehicle' milage",ob.milage)