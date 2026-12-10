class Product:
    name = ""
    price = 0.0
    quantity = 0
    location = ""

    @staticmethod
    def is_valid_product_name(name):
        return isinstance(name, str) and len(name) > 0

    def __init__(self, name="", price=0.0, quantity=0, location=""):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.location = location

    def apply_discount(self, discount_percentage):
        discount_amount = self.price * (discount_percentage / 100)
        self.price -= discount_amount

    def is_in_stock(self):
        return self.quantity > 0

    def restock(self, additional_quantity):
        self.quantity += additional_quantity

    def __str__(self):
        return f"Product Name: {self.name}, Price: ${self.price}, Quantity: {self.quantity} pcs, Location: {self.location}"

def old_main():
    white_tea = Product()
    white_tea.name = "White Tea"
    white_tea.price = 123.5
    white_tea.quantity = 50
    white_tea.location = "Store A"
    white_tea.weight = 0.5  # Adding a new attribute 'weight' to the Product class

    print(f"Product Name: {white_tea.name}")
    print(f"Product Price: ${white_tea.price}")
    print(f"Product Quantity: {white_tea.quantity}")
    print(f"Product Location: {white_tea.location}")
    print(f"Product Weight: {white_tea.weight}")
    print("---------------------")

    black_tea = Product("Black Tea", 133.5, 5)

    black_tea.apply_discount(10)  # Apply a 10% discount to the black tea product

    print(f"Product Name: {black_tea.name}")
    print(f"Product Price: ${black_tea.price}")
    print(f"Product Quantity: {black_tea.quantity}")
    print(f"Product Location: {black_tea.location}")
    print("---------------------")

    green_tea = Product("Green Tea", 140.2, 0, "Store A")
    print(f"Product Name: {green_tea.name}")
    print(f"Product Price: ${green_tea.price}")
    print(f"Product Quantity: {green_tea.quantity}")
    print(f"Product Location: {green_tea.location}")

    if not green_tea.is_in_stock():
        green_tea.restock(20)  # Restock the green tea product with 20 additional units

    print("---------------------")
    print(f"Updated Product Quantity: {green_tea.quantity}")

def red_main():
    name_input = input("Enter product name: ")
    if not Product.is_valid_product_name(name_input):
        print("Invalid product name. Please enter a valid name.")
    else:
        red_tea = Product(name_input, 150.0, 10, "Store B")
        print(f"Product Name: {red_tea.name}")

def main():
    blue_tea = Product("Blue Tea", 160.0, 15, "Store C")
    print(blue_tea)
    purple_tea = Product("Purple Tea", 170.0, 0, "Store D")
    print(purple_tea)
    
if __name__ == "__main__":
    main()

