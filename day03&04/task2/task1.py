def calculate_marks(marks):
    lowest = min(marks)
    highest = max(marks)
    average = sum(marks) / len(marks)

    return (lowest, highest, average)

marks = [85, 70, 95, 80, 90]

low, high, avg = calculate_marks(marks)

print("Lowest Marks:", low)
print("Highest Marks:", high)
print("Average Marks:", avg)
