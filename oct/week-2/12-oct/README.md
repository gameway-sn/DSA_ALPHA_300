# Day 12 · 12-oct (Mon)

**Topic**: Variable-size sliding window

**DON'T REACH FOR**: `sum()` on slices. Shrink the window with a pointer.

## 📝 Problems & Solutions

### Problem 1: Minimum Size Subarray Sum

- **Solution File**: [`problem_1_minimum_size_subarray_sum.py`](./problem_1_minimum_size_subarray_sum.py)
- **Approach**: Expand the window to the right and track its running sum. While the sum meets the target, record the current length and shrink the window from the left.
  The positive input values let both pointers move forward throughout the scan.
- **Time Complexity**: `O(N)` because each pointer advances at most `N` times.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. When the sum never reaches the target, the minimum remains infinite and the method returns `0`.

### Problem 2: Longest Subarray with Sum K

Awaiting submission.

### Problem 3: Fruit Into Baskets

Awaiting submission.

## 💬 Discord Submission Command

Use this command once all three solution files are published.

```text
/done day12 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/12-oct/problem_1_minimum_size_subarray_sum.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/12-oct/problem_2_longest_subarray_with_sum_k.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/12-oct/problem_3_fruit_into_baskets.py
```
