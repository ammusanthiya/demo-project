#### 1. Create a base(Parent) class Vehicle with the following attributes and methods:
        # make (a method that prints "making the vehicle")
        # model (a method that prints "Model of the vehicle is, print the model")
        # start() (a method that prints "The vehicle is starting")
        # stop() (a method that prints "The vehicle is stopping")
 
#### 2. Create a subclass(child) ElectricVehicle that inherits from Vehicle and adds a method:
        # charge() (a method that prints "Charging the vehicle")

#### 3. Create another subclass GasVehicle that inherits from Vehicle and adds a method:
        # refuel() (a method that prints "Refueling the vehicle")

#### 4. Create instances of ElectricVehicle and GasVehicle and demonstrate their behaviors (e.g., calling
        # start(), stop(), charge(), refuel()).

class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model
    def make_Vehicle(self):
            print("Making the vehicle:", self.make)
    def model_Vehicle(self):
            print("Model of the vehicle is:", self.model)
    def start(self):
            print("The vehicle is starting")
    def stop(self):
            print("The vehicle is stopping")

class ElectricVehicle(Vehicle):
    def charge(self):
        print("Charging the vehicle")

class  GasVehicle(Vehicle):
    def refuel(self):
        print("Refueling the vehicle")

result = ElectricVehicle("Audi","Q4 e-tron")
result.make_Vehicle()
result.model_Vehicle()
result.start()
result.charge()
result.stop()

print()
print()

answer = GasVehicle("Jeep", "Wrangler")
answer.make_Vehicle()
answer.model_Vehicle()
answer.start()
answer.refuel()
answer.stop()





