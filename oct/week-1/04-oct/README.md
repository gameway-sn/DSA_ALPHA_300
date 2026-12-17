# Day 4 · 04-oct (Sun)

**Topic**: Running state in one pass  
**DON'T REACH FOR**: `itertools.accumulate(), max() across slices.`

---

## 📝 Problems & Solutions

### Problem 1: Running Sum of 1d Array
- **Solution File**: [`problem_1_running_sum_of_1d_array.py`](./problem_1_running_sum_of_1d_array.py)
- **Approach**:
  Compute the prefix sum in-place in a single pass starting from index `1`, adding `nums[i - 1]` to `nums[i]` at each step without using `itertools.accumulate()`.
- **Time Complexity**: `O(N)` where `N` is the length of `nums`.
- **Space Complexity**: `O(1)` auxiliary space (in-place modification).
- **Edge Case Missed on First Attempt**:
  Single-element arrays (`len(nums) == 1`), where `range(1, 1)` is empty and `nums` is returned unchanged.

---

### Problem 2: Max Consecutive Ones
- **Solution File**: [`problem_2_max_consecutive_ones.py`](./problem_2_max_consecutive_ones.py)
- **Approach**:
  Maintain a running counter `c` for the current streak of consecutive `1`s and `m` for the maximum streak seen so far. Iterate through `nums`: increment `c` and update `m = max(m, c)` when encountering `1`, or reset `c = 0` when encountering `0`.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (single pass).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Updating `m` only when a `0` is encountered would miss a streak of `1`s that reaches the end of the array; updating `m` on every `1` handles trailing streaks cleanly.

---

### Problem 3: Best Time to Buy and Sell Stock
- **Solution File**: [`problem_3_best_time_to_buy_and_sell_stock.py`](./problem_3_best_time_to_buy_and_sell_stock.py)
- **Approach**:
  Track the lowest buy price index `i` seen so far and the maximum profit `p` in a single pass. For each day `j`, if `prices[j] < prices[i]`, update `i = j`; otherwise compute the profit `prices[j] - prices[i]` and update `p = max(p, prices[j] - prices[i])`.
- **Time Complexity**: `O(N)` where `N` is the length of `prices` (single pass).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Monotonically decreasing prices (e.g., `[7, 6, 4, 3, 1]`) where no profitable transaction exists; initializing `p = 0` ensures `0` is returned instead of a negative profit.


#### Alternative Solution (v2)

- **Solution File**: [`problem_3_best_time_to_buy_and_sell_stock_v2.py`](./problem_3_best_time_to_buy_and_sell_stock_v2.py)
- **Approach**:
  Track the index `i` of the lowest price seen so far.
  Compute each day's profit as `s = prices[j] - prices[i]` and keep the largest profit in `m`.
- **Time Complexity**: `O(N)` for one pass over the prices.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. Empty and decreasing price lists both return `0`.

---

## 💬 Discord Submission Command
```text
/done day4 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/04-oct/problem_1_running_sum_of_1d_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/04-oct/problem_2_max_consecutive_ones.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/04-oct/problem_3_best_time_to_buy_and_sell_stock_v2.py
```

