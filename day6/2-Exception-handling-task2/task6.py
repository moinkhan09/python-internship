def process_order(order):
    try:
        item = order["item"]
        price = order["price"]

    except KeyError:
        print("Error: Required order details are missing.")

    else:
        print("Item:", item)
        print("Price:", price)

    finally:
        print("Processing complete")


process_order({"item": "Laptop", "price": 50000})

print()

process_order({"item": "Mobile"})
