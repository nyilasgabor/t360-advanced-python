from Car import Car
from Motorcycle import Motorcycle
from Dealership import Dealership

toyota = Car("Toyota", 20000, 80000, 4)
honda_motor = Motorcycle("Honda", 7000, 120000, 1000)

dealership = Dealership()
dealership.add(toyota)
dealership.add(honda_motor)
print("--- Vehicles in stock ---")
dealership.display()
dealership.calculate()

dealership.sell(toyota)
print("--- Vehicles in stock after selling Toyota ---")
dealership.display()
dealership.calculate()
