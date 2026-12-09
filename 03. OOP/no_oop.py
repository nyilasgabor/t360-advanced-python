products = [
    { "Name": "White Tea", "Price": 123.5, "Quantity": 50, "Location": "Store A"},
    { "Name": "Black Tea", "Price": 133.5, "Quantity": 5,  "Location": "Store B"},
    { "Name": "Green Tea", "Price": 140.2, "Quantity": 15, "Location": "Store A"},
]

def is_in_stock(product):
    return product["Quantity"] > 0

def apply_discount(product, discount_percentage):
    discount_amount = product["Price"] * (discount_percentage / 100)
    product["Price"] -= discount_amount
    return product

def restock(product, additional_quantity):
    product["Quantity"] += additional_quantity


apply_discount(products[1], 10)  # Apply a 10% discount to the second product
print(products[1])  # Print the updated product details

restock(products[2], 20)  # Restock the third product with 20 additional units
print(products[2])  # Print the updated product details

