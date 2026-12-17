products = {
    "Mobile": 15000,
    "Laptop": 55000,
    "Tablet": 25000,
    "Headphones": 3000
}

sorted_products = dict(sorted(products.items(), key=lambda x: x[1], reverse=True))

print(sorted_products)
