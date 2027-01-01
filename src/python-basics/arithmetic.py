price = 1500
quantity = 3
discount_percentage = 10
delivery_cost = 250


def calculate_subtotal(price, quantity):
    return price * quantity


def calculate_discount(price, quantity, discount_percentage):
    subtotal = calculate_subtotal(price, quantity)
    return subtotal * (discount_percentage / 100)

def calculate_total_with_discount(price, quantity, discount_percentage):
    price_with_discount = calculate_discount(price, quantity, discount_percentage)
    subtotal = calculate_subtotal(price, quantity)
    return subtotal - price_with_discount

def calculate_total(price, quantity, discount_percentage, delivery_cost):
    total_with_discount = calculate_total_with_discount(price, quantity, discount_percentage)
    return total_with_discount + delivery_cost

subtotal = calculate_subtotal(price, quantity)
discount = calculate_discount(price, quantity, discount_percentage)
total_with_discount = calculate_total_with_discount(price, quantity, discount_percentage)
total = calculate_total(price, quantity, discount_percentage, delivery_cost)

print(f'Subtotal: {subtotal}')
print(f'Discount: {discount}')
print(f'After discount: {total_with_discount}')
print(f'Total: {total}')
