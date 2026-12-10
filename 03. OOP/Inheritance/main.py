from Product import Product
from VirtualProduct import VirtualProduct
from Order import Order

product = Product("Laptop", "High-performance laptop", 1000, 10, "Warehouse A")
virtual_product = VirtualProduct("E-book", "Learn Python Programming", 20, "https://example.com/download/ebook")

product.apply_discount(10)
virtual_product.apply_discount(5)

print(f"Product: {product.name}, Price after discount: ${product.price}")
print(f"Virtual Product: {virtual_product.name}, Price after discount: ${virtual_product.price}")
print("------------------------------")

all_products = [product, virtual_product]
for actual_product in all_products:
    actual_product.apply_discount(2)
    print(actual_product.get_details())

print("------------------------------")
my_order = Order()
my_order.add_product(product)
my_order.add_product(virtual_product)
my_order.add_product(Product("Smartphone", "Latest model smartphone", 800, 5, "Warehouse B"))

my_order.display_details()