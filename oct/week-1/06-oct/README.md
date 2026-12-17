# Day 6 · 06-oct (Tue)

**Topic**: Prefix sum basics  
**DON'T REACH FOR**: `itertools.accumulate(). Build the prefix array with a loop.`

---

## 📝 Problems & Solutions

### Problem 1: Running Sum of 1d Array
- **Solution File**: [`problem_1_running_sum_of_1d_array.py`](./problem_1_running_sum_of_1d_array.py)
- **Approach**:
  Build the prefix sum in-place using a loop starting from index `1`, adding `nums[i - 1]` to `nums[i]` at each step without using `itertools.accumulate()`.
- **Time Complexity**: `O(N)` where `N` is the length of `nums`.
- **Space Complexity**: `O(1)` auxiliary space (in-place modification).
- **Edge Case Missed on First Attempt**:
  Single-element arrays (`len(nums) == 1`), where `range(1, 1)` is empty and `nums` is returned unchanged.

---

### Problem 2: Find Pivot Index
- **Solution File**: [`problem_2_find_pivot_index.py`](./problem_2_find_pivot_index.py)
- **Approach**:
  Compute the total sum `t = sum(nums)` upfront and maintain the running left sum `ls`. For each index `i`, derive the right sum as `rs = t - ls - nums[i]`; if `ls == rs`, return `i`, otherwise add `nums[i]` to `ls`.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (single pass after computing total sum).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Pivot at index `0` (where left sum is `0` and right sum `t - nums[0]` is `0`, e.g., `[2, 1, -1]`) or at the last index `N - 1`; checking `ls == rs` before updating `ls` handles index `0` cleanly.


#### Alternative Solution (v2)

- **Solution File**: [`problem_2_find_pivot_index_v2.py`](./problem_2_find_pivot_index_v2.py)
- **Approach**:
  Use the total sum and a running left sum to calculate the right sum at each index.
  Return the first index where both sums match, then return `-1` if the scan finds no match.
- **Time Complexity**: `O(N)` to compute the total and scan for the pivot.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. With multiple pivots, such as in `[0, 0, 0]`, the scan returns the leftmost one.

---

### Problem 3: Range Sum Query - Immutable
- **Solution File**: [`problem_3_range_sum_query_immutable.py`](./problem_3_range_sum_query_immutable.py)
- **Approach**:
  Store `nums` on initialization and compute each `sumRange(left, right)` query directly by slicing `self.nums[left : right + 1]` and summing its elements.
- **Time Complexity**: `O(1)` for `__init__`, `O(N)` per `sumRange` query (where `N = right - left + 1`).
- **Space Complexity**: `O(1)` auxiliary space (storing reference to `nums`; slicing creates a temporary copy of size `right - left + 1`).
- **Edge Case Missed on First Attempt**:
  Single-element range queries where `left == right`, requiring `right + 1` as the exclusive upper slice bound.

---

## 💬 Discord Submission Command
```text
/done day6 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/06-oct/problem_1_running_sum_of_1d_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/06-oct/problem_2_find_pivot_index_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/06-oct/problem_3_range_sum_query_immutable.py
```

