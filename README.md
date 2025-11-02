#  Problem 2: Find the Maximum Subarray Sum (Kadane’s Algorithm)

###  Problem Statement
Given an integer array `nums`, find the **contiguous subarray** (containing at least one number) which has the **largest sum** and return its sum.

---

###  Example

```python
Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6
Explanation: The subarray [4, -1, 2, 1] has the largest sum = 6.
```

### Approach — Kadane’s Algorithm

---

Kadane’s Algorithm works by keeping track of two variables:
1. current_sum → maximum subarray sum ending at the current index.
2. max_sum → maximum sum found so far across all indices.

At each step, decide whether to:
- continue the current subarray (`current_sum + array[i]`), or
- start a new subarray from the current element (`array[i]`).

The maximum of these two becomes the new `current_sum`.
Then update `max_sum` if `current_sum` is greater.

---

### Algorithm Steps

---

1. Initialize current_sum = array[0] and max_sum = array[0].
2. Traverse the array from index 1 to end:
    - Update current_sum = max(array[i], current_sum + array[i])
    - Update max_sum = max(max_sum, current_sum)
3. Return max_sum.

---

### Code Implementation

```python
def find_maximum_subarray(array):
    if len(array) == 0:
        return "Please provide at least one value in the array"
    
    current_sum = array[0]
    max_sum = array[0]
    
    for idx in range(1, len(array)):
        current_sum = max(array[idx], current_sum + array[idx])
        max_sum = max(max_sum, current_sum)
    
    return max_sum


# 🧪 Test Cases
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
```

---

###  Time & Space Complexity
- **Time Complexity:** O(n) — each element is visited once.
- **Space Complexity:** O(1) — Only a few extra variables used.

---

### Output Example

---

```
Case1: Maximum Subarray sum : 6
Case2: Maximum Subarray sum : 23
Case3: Maximum Subarray sum : -1
Case4: Maximum Subarray sum : 6
Case5: Maximum Subarray sum : -1
Case6: Maximum Subarray sum : 1
Case7: Maximum Subarray sum : 23
Case8: Maximum Subarray sum : 48
Case9: Maximum Subarray sum : 0
Case10: Maximum Subarray sum : 2
Case11: Maximum Subarray sum : Please provide at least one value in the array

```
---