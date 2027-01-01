catalog = [
    {
        "id": 101,
        "name": "MacBook Pro",
        "price": 2500,
        "tags": ["apple", "laptop", "premium", "apple"],
        "stock": {
            "available": 10,
            "reserved": 3
        },
        "ratings": [5, 4, 5, 3, 5]
    },
    {
        "id": 102,
        "name": "iPhone",
        "price": 1200,
        "tags": ["apple", "phone", "premium", "phone"],
        "stock": {
            "available": 20,
            "reserved": 5
        },
        "ratings": [4, 5, 3, 5, 4, 5]
    }
]


def get_product_names(catalog):
    product_names = []
    for product in catalog:
        product_names.append(product["name"])
    return product_names


def find_most_expensive(catalog):
    max_price = 0
    max_price_product = catalog[0]["name"]
    for product in catalog:
        if product["price"] > max_price:
            max_price = product["price"]
            max_price_product = product["name"]
    return max_price_product


def find_all_unique_tags(catalog):
    unique_tags = set()
    for product in catalog:
        unique_tags.update(product["tags"])
    return unique_tags


def find_all_common_tags(catalog):
    common_tags = []
    for product in catalog:
        common_tags.append(set(product["tags"]))
    return set.intersection(*common_tags)


def find_first_product_unique_tags(catalog):
    first_product_tags = set(catalog[0]["tags"])
    all_unique_tags = find_all_unique_tags(catalog[1:])
    return first_product_tags - all_unique_tags


def count_total_available_products(catalog):
    total_available = 0
    for product in catalog:
        total_available += product["stock"]["available"]
    return total_available


def count_total_resrved_products(catalog):
    total_reserved = 0
    for product in catalog:
        total_reserved += product["stock"]["reserved"]
    return total_reserved


def count_total_stock_value(catalog):
    total_available_prices = 0
    for product in catalog:
        total_available_prices += product["price"] * product["stock"]["available"]
    return total_available_prices


def count_last_three_ratings(catalog):
    last_three_ratings = []
    for product in catalog:
        last_three_ratings.append(product["ratings"][-3:])
    return last_three_ratings


def are_all_products_premium(catalog):
    all_premium = True

    for product in catalog:
        if "premium" not in product["tags"]:
            all_premium = False
            break

    return all_premium


def are_all_products_available(catalog):
    all_available = True

    for product in catalog:
        if product["stock"]["available"] <= 0:
            all_available = False
            break

    return all_available

def has_unavailable_product(catalog):
    has_unavailable = False

    for product in catalog:
        if product["stock"]["available"] <= 0:
            has_unavailable = True
            break

    return has_unavailable

def generate_catalog_report(catalog):
    result_dict = {}

    result_dict['product_names'] = get_product_names(catalog)
    result_dict['most_expensive'] = find_most_expensive(catalog)
    result_dict['unique_tags'] = find_all_unique_tags(catalog)
    result_dict['common_tags'] = find_all_common_tags(catalog)
    result_dict['first_product_only_tags'] = find_first_product_unique_tags(catalog)
    result_dict['total_available'] = count_total_available_products(catalog)
    result_dict['total_reserved'] = count_total_resrved_products(catalog)
    result_dict['total_stock_value'] = count_total_stock_value(catalog)
    result_dict['last_ratings'] = count_last_three_ratings(catalog)
    result_dict['all_premium'] = are_all_products_premium(catalog)
    result_dict['all_available'] = are_all_products_available(catalog)
    result_dict['has_unavailable'] = has_unavailable_product(catalog)

    return result_dict


print(generate_catalog_report(catalog))
