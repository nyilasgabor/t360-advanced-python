from Vehicle import Vehicle

class Motorcycle(Vehicle):
    def __init__(self, brand, price, mileage, engine_size):
        super().__init__(brand, price, mileage)
        self.engine_size = engine_size

    def is_sport_bike(self):
        return self.engine_size > 600

    def get_details(self):
        return super().get_details() + f", Engine Size: {self.engine_size}" + f", Sport Bike: {'Yes' if self.is_sport_bike() else 'No'}"