class BaseProduct:
    def __init__(self, name, description, price):
        self.name = name
        self.description = description
        self.price = price

    def apply_discount(self, discount_percentage):
        discount_amount = self.price * discount_percentage / 100
        self.price -= discount_amount