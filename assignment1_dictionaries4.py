prices = {"apple": 250, "banana": 120, "mango": 300}
cart = {"apple": 2, "mango": 3}

total = 0
for item, qty in cart.items():
    total += prices[item] * qty

print(f"Total: Rs. {total}")