# Day 4 · 04-oct (Sun)

**Topic**: Running state in one pass  
**DON'T REACH FOR**: `itertools.accumulate(), max() across slices.`

---

## 📝 Problems & Solutions

### Problem 2: Max Consecutive Ones
- **Solution File**: [`problem_2_max_consecutive_ones.py`](./problem_2_max_consecutive_ones.py)
- **Approach**:
  Maintain a running counter `c` for the current streak of consecutive `1`s and `m` for the maximum streak seen so far. Iterate through `nums`: increment `c` and update `m = max(m, c)` when encountering `1`, or reset `c = 0` when encountering `0`.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (single pass).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Updating `m` only when a `0` is encountered would miss a streak of `1`s that reaches the end of the array; updating `m` on every `1` handles trailing streaks cleanly.

---

## 💬 Discord Submission Command
```text
/done day4 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/04-oct/problem_1_running_sum_of_1d_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/04-oct/problem_2_max_consecutive_ones.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/04-oct/problem_3_best_time_to_buy_and_sell_stock.py
```

