products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]


def reduce(function, items, initial):
    result = initial
    for item in items:
        result = function(result, item)
    return result


cheap_products = list(filter(lambda p: p["price"] < 100, products))
print(cheap_products)

names_and_prices = list(map(lambda p: (p["name"], p["price"]), products))
print(names_and_prices)

sorted_products = sorted(products, key=lambda p: p["price"])
print(sorted_products)

total_price = reduce(lambda total, p: total + p["price"], products, 0)
print(total_price)