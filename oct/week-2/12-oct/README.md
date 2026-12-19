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

- **Solution File** — [problem_2_longest_subarray_with_sum_k.py](./problem_2_longest_subarray_with_sum_k.py)
- **Approach** — Record the earliest index of each prefix sum in a dictionary. At each index, look up the current prefix sum minus `k` to find the longest qualifying subarray ending there.
  This works with negative values as well as positive values and zeros.
- **Time Complexity** — `O(N)` on average with dictionary lookups.
- **Space Complexity** — `O(N)` auxiliary space for the prefix sums.
- **Edge Case Missed on First Attempt** — No earlier attempt was supplied. Seeding the zero prefix at index `-1` lets the method count subarrays that start at index `0`. For `[2, -2, 3]` with `k = 3`, it returns `3`.

### Problem 3: Fruit Into Baskets

- **Solution File** — [problem_3_fruit_into_baskets.py](./problem_3_fruit_into_baskets.py)
- **Approach** — Expand the window to the right and count each fruit type. When a third type enters, move the left pointer and remove types whose counts reach zero.
  Once the window contains at most two types, update the longest length.
- **Time Complexity** — `O(N)) because each pointer advances at most `N` times.
- **Space Complexity** — `O(1)` auxiliary space because the dictionary holds at most three fruit types.
- **Edge Case Missed on First Attempt** — No earlier attempt was supplied. With `[1, 1, 2, 3, 2, 3]`, both copies of `1` must leave the window before its type is removed. The longest valid window has length `4`.

## 💬 Discord Submission Command

```text
/done day12 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/12-oct/problem_1_minimum_size_subarray_sum.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/12-oct/problem_2_longest_subarray_with_sum_k.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/12-oct/problem_3_fruit_into_baskets.py
```
