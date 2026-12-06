import numpy as np
n = int(input("Enter n: ").strip())
elements = list(map(int, input(f"Enter {n} space-separated integers: ").strip().split()))
arr = np.array(elements[:n])
print(f"Maximum: {np.max(arr)}")
print(f"Minimum: {np.min(arr)}")
print(f"Mean: {np.mean(arr):.2f}")
print(f"Elements at odd indices: {arr[1::2]}")
added_arr = arr + 5
print(f"Array after adding 5: {added_arr}")
