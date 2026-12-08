
import numpy as np

print("=" * 45)
print("       IMAGE DATA PROCESSING TOOL")
print("=" * 45)


pixels = np.arange(10, 161, 10)

image = pixels.reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(image)
print("Shape       :", image.shape)
print("Dimensions  :", image.ndim)


print("\n--- 2. Pixel Indexing ---")

print("Top-left pixel [0, 0]:", image[0, 0])
print("Bottom-right pixel [-1, -1]:", image[-1, -1])

row = int(input("Enter row index (0-3) to inspect: "))
column = int(input("Enter column index (0-3) to inspect: "))

if 0 <= row < 4 and 0 <= column < 4:
    print(f"Pixel at ({row}, {column}):", image[row, column])
else:
    print("Invalid row or column index!")



print("\n--- 3. Slicing & Cropping ---")

col = int(input("Enter column index (0-3) to extract full column: "))

if 0 <= col < 4:
    print(f"Column {col} pixels:", image[:, col])
else:
    print("Invalid column index!")


cropped = image[:2, :2].copy()

print("\nCropped Top-Left 2x2 Region:")
print(cropped)

brightness = int(input(
    "Enter brightness value to add to cropped patch (e.g., 25): "
))


cropped += brightness

print("\nBrightened Crop:")
print(cropped)

print("\nOriginal Image Top-Left [0, 0] Still Unchanged:",
      image[0, 0])




print("\n--- 4. Reshaping & Orientation ---")


reshaped = image.reshape(2, 8)

print("Reshaped (2x8):")
print(reshaped)


transposed = image.T

print("\nTransposed (.T):")
print(transposed)

flattened = image.flatten()

print("\nFlattened Back to 1D:", flattened)
print("Flattened Shape:", flattened.shape)

print("=" * 45)
