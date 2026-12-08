import numpy as np

print("============================================")
print("       DATA ANALYSIS & VARIATION TOOL")
print("============================================\n")


n = int(input("How many values do you want to analyze? "))
values = []

for i in range(1, n + 1):
    val = float(input(f"Enter value {i}: "))
    values.append(val)

data = np.array(values)


total = np.sum(data)
mean = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)
variance = np.var(data)
std_dev = np.std(data)

print("\n--- Dataset Summary ---")
print("Values Entered   :", data)
print("Total Count      :", n)
print(f"Sum              : {total:.2f}")
print(f"Mean (Average)   : {mean:.2f}")
print(f"Minimum          : {minimum:.2f}")
print(f"Maximum          : {maximum:.2f}")


print("\n--- Spread & Variation Measures ---")
print(f"Variance (var)   : {variance:.2f}")
print(f"Std Deviation (std): {std_dev:.2f}")

if std_dev < 10:
    print("Spread Insight   : Low variation (values stay close to the mean).")
else:
    print("Spread Insight   : High variation (values are widely spread out).")

above_mean = data[data > mean]

print("\n--- Values Above Mean ---")
print("Above-Mean Values :", above_mean)
print("Count Above Mean  :", len(above_mean))
print("============================================")
