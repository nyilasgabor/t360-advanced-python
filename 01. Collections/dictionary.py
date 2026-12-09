product = {
    "Name": "White Tea",
    "Price": 123.5,
    "Quantity": 50
}

print(product["Name"])
print(product["Price"])
print(product["Quantity"])

product["Name"] = "Black Tea"

product["Description"] = """    A type of tea
    that is more oxidized than
    oolong, green, and white teas."""

print(product["Description"])

# print(product["Weight"]) # KeyError: 'Weight'

print("---------------------")

for key in product:
    print(key, " - ", product[key])

print("---------------------")

for key, value in product.items():
    print(f"{key} -> {value}")
