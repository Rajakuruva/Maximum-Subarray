# Find the Maximum Subarray Sum (Kadane’s Algorithm)

def find_maximum_subarray(array):
    if len(array)<2:
        return array
    
    current_sum = array[0]
    max_sum = array[0]
    for idx in range(1, len(array)):
        current_sum = max(array[idx], current_sum + array[idx])
        max_sum = max(max_sum, current_sum)
    return max_sum

array_data_1 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
array_data_2 = [5, 4, -1, 7, 8]
array_data_3 = [-5, -3, -1, -7]
array_data_4 = [4, -1, 2, 1, -5, 4]
array_data_5 = [-2, -1, -3, -4]
array_data_6 = [-2, -1, -3, -4, 1]
array_data_7 = [2, 1, 3, 4, 1, 2, 1, 5, 4]
array_data_8 = [27, 1, 3, 4, 1, 2, 1, 5, 4]
array_data_9 = [0, 0, 0, 0]
array_data_10 = [2]
array_data_11 = []

print("Case1: Maximum Subarray sum :", find_maximum_subarray(array_data_1))
print("Case2: Maximum Subarray sum :", find_maximum_subarray(array_data_2))
print("Case3: Maximum Subarray sum :", find_maximum_subarray(array_data_3))
print("Case4: Maximum Subarray sum :", find_maximum_subarray(array_data_4))
print("Case5: Maximum Subarray sum :", find_maximum_subarray(array_data_5))
print("Case6: Maximum Subarray sum :", find_maximum_subarray(array_data_6))
print("Case7: Maximum Subarray sum :", find_maximum_subarray(array_data_7))
print("Case8: Maximum Subarray sum :", find_maximum_subarray(array_data_8))
print("Case9: Maximum Subarray sum :", find_maximum_subarray(array_data_9))
print("Case10: Maximum Subarray sum :", find_maximum_subarray(array_data_10))
print("Case11: Maximum Subarray sum :", find_maximum_subarray(array_data_11))

# Time Complexity: O(n)
# Memory Complexity: O(1)