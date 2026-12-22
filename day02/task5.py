height_cm = "175"
weight_kg = "68.5"

# Convert strings into numeric values
height_cm = float(height_cm)
weight_kg = float(weight_kg)

# Convert height from cm to meters
height_m = height_cm / 100

# Calculate BMI
BMI = weight_kg / (height_m * height_m)

# Print results
print("Height in meters:", height_m)
print("Weight in kg:", weight_kg)
print("Your BMI is:", round(BMI, 2))
