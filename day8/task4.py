class Bird:
    def fly(self):
        print("Bird is flying in the sky")

class Airplane:
    def fly(self):
        print("Airplane is flying in the air")

class Drone:
    def fly(self):
        print("Drone is flying using its motors")

def make_it_fly(obj):
    obj.fly()

bird = Bird()
airplane = Airplane()
drone = Drone()

make_it_fly(bird)
make_it_fly(airplane)
make_it_fly(drone)
