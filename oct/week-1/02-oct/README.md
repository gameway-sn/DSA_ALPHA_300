# Day 2 · 02-oct (Fri)

**Topic**: Array scan — min/max/reverse

**DON'T REACH FOR**: `max(), min(), nums.reverse(), nums[::-1]. Write the loop yourself.`

## Problems & Solutions

### Problem 1: Find Max in Array

Solution pending.

### Problem 2: Second Largest Element in Array

- **Solution File**: [`problem_2_second_largest_element_in_array.py`](./problem_2_second_largest_element_in_array.py)
- **Approach**: Scan the array once while tracking the two largest distinct values. When a new maximum appears, move the old maximum into second place. Otherwise, update second place only when the current value is distinct from the maximum and greater than the current runner-up.
- **Time Complexity**: `O(N)`.
- **Space Complexity**: `O(1)`.
- **Edge Case Missed on First Attempt**: No failing case was identified for positive inputs. Repeated maxima never count as second largest, so an all-equal array returns `-1`. The initial values assume positive inputs.

### Problem 3: Reverse Array

Solution pending.

## Discord Submission Command

The complete command requires solutions for Find Max in Array and Reverse Array.
