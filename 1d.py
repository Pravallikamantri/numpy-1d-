import numpy as np

data = [5, 10, 15, 20, 25]
arr = np.array(data)

print("1D Array:", arr)
print("Dimension:", arr.ndim)
print("Size of array:", arr.size)
print("Data type:", arr.dtype)

print("First element:", arr[0])
print("Last element:", arr[-1])

print("Elements from index 1 to 3:", arr[1:4])
print("Elements from start to index 2:", arr[:3])
print("Elements from index 2 to end:", arr[2:])
print("Every alternate element:", arr[::2])
print("Reversed array:", arr[::-1])

print("Sum of elements:", np.sum(arr))
print("Maximum value:", np.max(arr))
print("Minimum value:", np.min(arr))
print("Average value:", np.mean(arr))
