prices = [100, 200, 150, 300, 250, 400, 120, 350, 180, 500]

average = sum(prices) / len(prices)

result = [p for p in prices if p > average]

print("Average price:", average)
print("Prices above average:", result)
