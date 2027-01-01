products = [
    {
        "id": 1,
        "name": "MacBook Pro",
        "price": 2500,
        "tags": ["laptop", "apple", "premium"],
        "stock": {
            "available": 10,
            "reserved": 3
        }
    },
    {
        "id": 2,
        "name": "iPhone",
        "price": 1200,
        "tags": ["phone", "apple", "premium"],
        "stock": {
            "available": 20,
            "reserved": 5
        }
    },
    {
        "id": 3,
        "name": "Samsung Galaxy",
        "price": 900,
        "tags": ["phone", "android"],
        "stock": {
            "available": 15,
            "reserved": 2
        }
    }
]

print(f'Second product name: {products[1]["name"]}')
print(f'Last product price: {products[-1]["price"]}')
print(f'Second tag of first product: {products[0]["tags"][1]}')
print(f'Count of reserver iPhone: {products[1]["stock"]["reserved"]}')

products[2]["tags"].append("sale")
print(f'Third product tags: {products[2]["tags"]}')

def product_with_discount(price, discount_percentage):
    return price * (1 - discount_percentage / 100)

products[0]["price"] = product_with_discount(products[0]["price"], 10)
print(f'First product price after discount: {products[0]["price"]}')

products[1]["stock"]["available"] += 5
print(f'iPhone availability in stock: {products[1]["stock"]["available"]}')

first_product_tag_set = set(products[0]["tags"])
second_product_tag_set = set(products[1]["tags"])
third_product_tag_set = set(products[2]["tags"])
print(f'Common tags: {first_product_tag_set & second_product_tag_set}')
print(f'Unique tags: {first_product_tag_set | second_product_tag_set | third_product_tag_set}')

first_product_reserved_count = products[0]['stock']['reserved']
second_product_reserved_count = products[1]['stock']['reserved']
third_product_reserved_count = products[2]['stock']['reserved']

print(f'Total reserved stock: {first_product_reserved_count + second_product_reserved_count + third_product_reserved_count}')