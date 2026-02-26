print(f"{50*"="}")
print(f"Create an Array and Basic Math")
print(f"{50*"="}")

import numpy as np

temps_celsius = np.array([22,25,28,24,26])
temps_fahrenheit = temps_celsius*1.8+32
average_fahrenheit = sum(temps_fahrenheit)/len(temps_fahrenheit)


print(f"Celsius: {temps_celsius}")
print(f"Fahrenheit: {temps_fahrenheit}")
print(f"Average Fahrenheit: {average_fahrenheit:.1f}")


print(f"{50*"="}")
print(f"Array Shape and Statistics")
print(f"{50*"="}")

import numpy as np

test_scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
difference = test_scores.max() - test_scores.min()

print(f"Shape: {test_scores.shape}")
print(f"Total elements: {test_scores.size}")
print(f"Highest score: {test_scores.max()}")
print(f"Lowest score: {test_scores.min()}")
print(f"Range: {difference}")


print(f"{50*"="}")
print(f" Performance Comparison")
print(f"{50*"="}")

import numpy as np
import time

#Numpy arange approach
numbers_numpy = np.arange(1,50001)
start = time.time()
sum_numpy = np.sum(numbers_numpy)
numpy_time = time.time() - start

#Python list approach
numbers_list = list(range(1,50001))
start = time.time()
total_sum = sum(range(1,50001))
python_time = time.time()-start

speedup = python_time/numpy_time

print(f"Numpy sum: {sum_numpy}")
print(f"Python sum: {total_sum}")
print(f"Numpy time: {numpy_time:.4f}")
print(f"Python time: {python_time:.4f}")
print(f"Numpy is {speedup:.1f}x faster")
