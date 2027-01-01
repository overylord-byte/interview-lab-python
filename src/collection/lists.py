cart = ["Apple", "Banana", "Milk", "Bread"]

print(f'Initial count: {len(cart)}')

cart.append("Cheese")
cart.remove("Banana")
cart[1] = "Orange juice"
cart.insert(0, "Chocolate")

print(f"Contains bread: {"Bread" in cart}")

print(f'Cart: {cart}')
print(f'Final count: {len(cart)}')
