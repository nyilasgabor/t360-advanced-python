from Product import Product
from VirtualProduct import VirtualProduct

product = Product("Laptop", "High-performance laptop", 1000, 10, "Warehouse A")
virtual_product = VirtualProduct("E-book", "Learn Python Programming", 20, "https://example.com/download/ebook")

product.apply_discount(10)
virtual_product.apply_discount(5)

print(f"Product: {product.name}, Price after discount: ${product.price}")
print(f"Virtual Product: {virtual_product.name}, Price after discount: ${virtual_product.price}")

all_products = [product, virtual_product]
for actual_product in all_products:
    actual_product.apply_discount(2)

print(f"Product: {product.name}, Price after discount: ${product.price}")
print(f"Virtual Product: {virtual_product.name}, Price after discount: ${virtual_product.price}")
