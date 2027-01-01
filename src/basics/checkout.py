VIP_DISCOUNT_PERCENTAGE = 20
PROMOCODE_DISCOUNT_PERCENTAGE = 10


def calculate_order_total(price, quantity, is_vip, has_promo, is_blocked):
    total_price = calculate_total_price(price, quantity, is_vip, has_promo, is_blocked)

    if total_price is not False:
        delivery_cost = calculate_delivery_cost(total_price)
        return total_price + delivery_cost
    else:
        return False


def calculate_discount(price, discount_percentage):
    return price * (discount_percentage / 100)


def apply_discount(price, discount):
    return price - discount


def calculate_total_price(price, quantity, is_vip, has_promo, is_blocked):
    if not is_blocked:
        if is_vip:
            discounted_price = apply_discount(price, calculate_discount(price, VIP_DISCOUNT_PERCENTAGE))
            return discounted_price * quantity
        elif has_promo:
            discounted_price = apply_discount(price, calculate_discount(price, PROMOCODE_DISCOUNT_PERCENTAGE))
            return discounted_price * quantity
        else:
            return price * quantity
    else:
        return False


def calculate_delivery_cost(order_amount):
    if order_amount < 1000:
        return 500
    elif 1000 <= order_amount < 3000:
        return 300
    elif 3000 <= order_amount < 5000:
        return 150
    return 0


print(calculate_order_total(100, 2, True, True, False))
print(calculate_order_total(100, 2, True, False, False))
print(calculate_order_total(100, 2, False, True, False))
print(calculate_order_total(100, 2, False, False, True))
print(calculate_order_total(100, 2, False, False, False))
