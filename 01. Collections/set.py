products = [
    { "Name": "White Tea", "Price": 123.5, "Quantity": 50, "Location": "Store A"},
    { "Name": "Black Tea", "Price": 133.5, "Quantity": 5, "Location": "Store B"},
    { "Name": "Green Tea", "Price": 140.2, "Quantity": 15, "Location": "Store A"},
]

unique_locations = set()

for product in products:
    unique_locations.add(product["Location"])

print(unique_locations)

if "Store A" in unique_locations:
    print("Store A is in the unique locations set")

