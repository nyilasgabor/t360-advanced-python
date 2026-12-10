from Vehicle import Vehicle

class Car(Vehicle):
    def __init__(self, brand, price, mileage, doors):
        super().__init__(brand, price, mileage)
        self.doors = doors

    def suitable_for_families(self):
        return self.doors >= 4

    def get_details(self):
        return super().get_details() + f", Doors: {self.doors}" + f", Family friendly: {'Yes' if self.suitable_for_families() else 'No'}"

    