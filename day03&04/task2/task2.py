product = ("Laptop", 50000, 2)

print("Original Product:", product)

# product[1] = 55000
# This gives TypeError because tuples cannot be changed.

updated_product = (product[0], 55000, product[2])

print("Updated Product:", updated_product)
