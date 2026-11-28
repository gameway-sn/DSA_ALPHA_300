# Day 6 · 06-oct (Tue)

**Topic**: Prefix sum basics  
**DON'T REACH FOR**: `itertools.accumulate(). Build the prefix array with a loop.`

---

## 📝 Problems & Solutions

### Problem 2: Find Pivot Index
- **Solution File**: [`problem_2_find_pivot_index.py`](./problem_2_find_pivot_index.py)
- **Approach**:
  Compute the total sum `t = sum(nums)` upfront and maintain the running left sum `ls`. For each index `i`, derive the right sum as `rs = t - ls - nums[i]`; if `ls == rs`, return `i`, otherwise add `nums[i]` to `ls`.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (single pass after computing total sum).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Pivot at index `0` (where left sum is `0` and right sum `t - nums[0]` is `0`, e.g., `[2, 1, -1]`) or at the last index `N - 1`; checking `ls == rs` before updating `ls` handles index `0` cleanly.

---

## 💬 Discord Submission Command
```text
/done day6 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/06-oct/problem_1_running_sum_of_1d_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/06-oct/problem_2_find_pivot_index.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/06-oct/problem_3_range_sum_query_immutable.py
```
