price = 45
budget = 500

# Total cost for 7 notebooks
total_cost = price * 7

# Maximum notebooks using floor division
notebooks = budget // price

# Money left using modulus
remaining_money = budget % price

print("Total cost for 7 notebooks:", total_cost, "rupees")
print("Notebooks you can buy:", notebooks)
print("Money left:", remaining_money, "rupees")
