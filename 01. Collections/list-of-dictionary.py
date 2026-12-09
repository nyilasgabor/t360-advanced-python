products = [
    { "Name": "White Tea", "Price": 123.5, "Quantity": 50},
    { "Name": "Black Tea", "Price": 133.5, "Quantity": 5},
    { "Name": "Green Tea", "Price": 140.2, "Quantity": 15},
]

totalPrice = 0

for product in products:
    print(product["Name"])
    totalPrice += product["Price"] * product["Quantity"]

print(f"Total Price: {totalPrice}") 
