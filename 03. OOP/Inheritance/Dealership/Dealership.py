from Car import Car
from Motorcycle import Motorcycle

class Dealership:
    def __init__(self):
        self.vehicles = []

    def display(self):
        for vehicle in self.vehicles:
            print(vehicle.get_details())

    def add(self, vehicle):
        self.vehicles.append(vehicle)

    def sell(self, vehicle):
        if vehicle in self.vehicles:
            self.vehicles.remove(vehicle)
            print(f"Sold: {vehicle.brand} for ${vehicle.price}")
        else:
            print("Vehicle not found in the dealership.")

    def calculate(self):
        total_value = sum(vehicle.price for vehicle in self.vehicles)
        print(f"--- Total stock value: ${total_value} ---")
