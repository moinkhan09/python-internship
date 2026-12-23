prices = [100, 250, 300, 150, 500, 400, 200, 350, 600, 450]

# Calculate average price
average = sum(prices) / len(prices)

# Get prices above average
result = [price for price in prices if price > average]

print("Average Price:", average)
print("Prices Above Average:", result)
