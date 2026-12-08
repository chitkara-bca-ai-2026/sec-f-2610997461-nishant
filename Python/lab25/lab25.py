
import numpy as np

print("=" * 45)
print("       SCIENTIFIC DATA PROCESSING TOOL")
print("=" * 45)

n = int(input("How many readings do you want to enter? "))

readings = []

for i in range(n):
    value = float(input(f"Enter reading {i+1}: "))
    readings.append(value)


readings = np.array(readings)


print("\n--- Array Details ---")

print("Original Readings:", readings)
print("Dimensions (ndim):", readings.ndim)
print("Shape:", readings.shape)
print("Total Items (size):", readings.size)
print("Data Type (dtype):", readings.dtype)

baseline = np.zeros(n)

print("Baseline (Zeros):", baseline)



print("\n--- Adjust Readings ---")

offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

adjusted_add = readings + offset
adjusted_multiply = readings * factor

print("\n--- Adjusted Arrays ---")

print(f"After adding {offset}:", adjusted_add)
print(f"After multiplying by {factor}:", adjusted_multiply)

print("=" * 45)
