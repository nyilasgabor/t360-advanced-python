from BaseProduct import BaseProduct

class Product(BaseProduct):
    def __init__(self, name, description, price, quantity, location):
        super().__init__(name, description, price)
        self.quantity = quantity
        self.location = location

    def get_details(self):
        return super().get_details() + f", Quantity: {self.quantity}, Location: {self.location}"

