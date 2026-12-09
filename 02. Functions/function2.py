def calculate_total(order_amount, shipping_fee=20):
    discount = 0.15 if order_amount > 200 else 0.05
    total = order_amount + shipping_fee - (order_amount * discount)

    print(f"Order Amount: {order_amount}")
    print(f"Shipping Fee: {shipping_fee}")
    print(f"Discount: {discount * 100}%")
    print(f"Total amount to pay: {total}")

    return total

total1 = calculate_total(1000)
total2 = calculate_total(100, 25)
total3 = calculate_total(1200)

print(f"Grand total: {total1 + total2 + total3}")
