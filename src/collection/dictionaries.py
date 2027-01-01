product = {
    "id": 101,
    "name": "MacBook Pro",
    "price": 2500,
    "quantity": 5,
    "category": "Electronics"
}

def price_with_discount(price, discount_percentage):
    return price * (1 - discount_percentage / 100)

print(f"Product name: {product["name"]}")
print(f"Product price: {product.get('price')}")
product["price"] = price_with_discount(product["price"], 20)
product["quantity"] += 3
product["in_stock"] = True
del product["category"]

print(f'Product contains discount: {"discount" in product}')
print(f'Product brand: {product.get("brand", "Unknown")}')
print(f'Product keys count: {len(product.keys())}')

print(product)



