def calculate_delivery_cost(order_amount):
    if order_amount < 1000:
        return 500
    elif 1000 <= order_amount <= 2999:
        return 300
    elif 3000 <= order_amount <= 4999:
        return 150
    return 0

print(calculate_delivery_cost(500))
print(calculate_delivery_cost(999))
print(calculate_delivery_cost(1000))
print(calculate_delivery_cost(2999))
print(calculate_delivery_cost(3000))
print(calculate_delivery_cost(4999))
print(calculate_delivery_cost(5000))
print(calculate_delivery_cost(10000))
