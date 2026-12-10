class Vehicle:
    def __init__(self, brand, price, mileage):
        self.brand = brand
        self.price = price
        self.mileage = mileage

    def needs_maintenance(self):
        return self.mileage > 100000

    def get_details(self):
        return f"Brand: {self.brand}, Price: {self.price}, Mileage: {self.mileage}"