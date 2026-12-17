# Day 10 · 10-oct (Sat)

**Topic**: Two pointers from both ends (merge)

**DON'T REACH FOR**: `sorted(nums1 + nums2)`. Merge from the back in-place.

## 📝 Problems & Solutions

### Problem 1: Merge Sorted Array

- **Solution File**: [`problem_1_merge_sorted_array.py`](./problem_1_merge_sorted_array.py)
- **Approach**: Read from the ends of both sorted inputs and write the larger value to the rightmost available slot in `nums1`.
  Stop when `nums2` is exhausted. Any unread values from `nums1` are already in their final positions.
- **Time Complexity**: `O(m + n)` in the worst case.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: The submitted solution handled empty inputs, but its temporary result list used linear extra space. The backward merge also handles `m = 0` by copying every element from `nums2` into `nums1`.

#### Alternative Solution (v2)

- **Solution File**: [`problem_1_merge_sorted_array_v2.py`](./problem_1_merge_sorted_array_v2.py)
- **Approach**: Use the same backward merge as v1. Cache the current `nums2` value and write it whenever it is at least as large as the unread `nums1` value or `nums1` is exhausted.
- **Time Complexity**: `O(m + n)` in the worst case.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: When `m = 0` or the first input is exhausted, `i` is `-1`. Checking `i >= 0` before reading `nums1[i]` avoids reading the last slot through Python's negative indexing.

#### Alternative Solution (v3)

- **Solution File** [problem_1_merge_sorted_array_v3.py](problem_1_merge_sorted_array_v3.py)
- **Approach** Compare the last unread values from both inputs and write the larger one into the last available slot of `nums1`. Copy any remaining values from `nums2`. Remaining values from `nums1` already occupy their final positions.
- **Time Complexity** `O(M + N)` in the worst case.
- **Space Complexity** `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** The submitted method returned `nums1`. The saved method returns `None`, including when either input has no values to merge.

### Problem 2: Squares of a Sorted Array

- **Solution File**: [`problem_2_squares_of_a_sorted_array.py`](./problem_2_squares_of_a_sorted_array.py)
- **Approach**: Compare the squares at both ends of the remaining input and write the larger one into the last available output slot.
  Move the chosen pointer inward and fill the result from right to left.
- **Time Complexity**: `O(N)` for `N` input values.
- **Space Complexity**: `O(N)` for the result and `O(1)` auxiliary space excluding the result.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. The `i <= j` condition processes the final element when both pointers meet, including a single-element input.

### Problem 3: Sort Array By Parity

- **Solution File**: [`problem_3_sort_array_by_parity.py`](./problem_3_sort_array_by_parity.py)
- **Approach**: Advance the left pointer past even values and move the right pointer left past odd values.
  When the left value is odd and the right value is even, swap them in place and move the right pointer left.
- **Time Complexity**: `O(N)` for `N` input values.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. With all odd values, the right pointer moves left until the pointers meet without performing a swap.

#### Alternative Solution (v2)

- **Solution File** [problem_3_sort_array_by_parity_v2.py](problem_3_sort_array_by_parity_v2.py)
- **Approach** Scan from left to right and swap each even value into the next position in the even prefix. Advance the write index after each swap and return the partitioned list.
- **Time Complexity** `O(N)` for one pass.
- **Space Complexity** `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** No failing case was identified. If every value is odd, the scan makes no swaps.

## 💬 Discord Submission Command

```text
/done day10 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/10-oct/problem_1_merge_sorted_array_v3.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/10-oct/problem_2_squares_of_a_sorted_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/10-oct/problem_3_sort_array_by_parity_v2.py
```
