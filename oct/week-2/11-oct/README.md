# Day 11 · 11-oct (Sun)

**Topic**: Fixed-size sliding window

**DON'T REACH FOR**: `sum(nums[i:i+k])` inside the loop (`O(N * k)`). Keep a running sum.

## 📝 Problems & Solutions

### Problem 1: Maximum Average Subarray I

- **Solution File**: [`problem_1_maximum_average_subarray_i.py`](./problem_1_maximum_average_subarray_i.py)
- **Approach**: Add each incoming value to the running sum and subtract the leftmost value when the window exceeds size `k`.
  Track the largest sum among complete windows and divide it by `k` once at the end.
- **Time Complexity**: `O(N)` for `N` input values.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. Initializing the best sum to negative infinity handles inputs whose window sums are all negative.

#### Alternative Solution (v2)

- **Solution File**: [problem_1_maximum_average_subarray_i_v2.py](./problem_1_maximum_average_subarray_i_v2.py)
- **Approach** — Maintain a running sum as elements enter and leave the fixed-size window.
  Divide each complete window's sum by `k` and keep the largest average.
- **Time Complexity** — `O(N)` for `N` input values.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — The original solution already handled all-negative windows. For `[-4, -2, -3]` with `k = 2`, this version also returns `-2.5`.

### Problem 2: Max Sum Subarray of Size K

- **Solution File**: [`problem_2_max_sum_subarray_of_size_k.py`](./problem_2_max_sum_subarray_of_size_k.py)
- **Approach**: Use the first complete window to initialize the running sum and the maximum.
  Slide the window by adding the incoming value and subtracting the value that leaves, then update the maximum.
- **Time Complexity**: `O(N)` for `N` input values.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: Starting the maximum at zero returned zero when every window sum was negative. For example, `[-4, -2, -3]` with `k = 2` should return `-5`.

### Problem 3: Mean of Array After Removing Some Elements

- **Solution File**: [`problem_3_mean_of_array_after_removing_some_elements.py`](./problem_3_mean_of_array_after_removing_some_elements.py)
- **Approach**: Sort the array and skip exactly `N // 20` positions at each end.
  Sum the remaining values by index and divide by the number of retained elements.
- **Time Complexity**: `O(N log N)` due to sorting.
- **Space Complexity**: `O(N)` worst-case auxiliary space for Python's sort. The summation uses `O(1)` extra space.
- **Edge Case Missed on First Attempt**: Skipping repeated values removed entire groups at the trim boundary. For an array of 20 identical values, exactly one position at each end is trimmed and the remaining 18 values have the original mean.

#### Alternative Solution (v2)

- **Solution File**: [`problem_3_mean_of_array_after_removing_some_elements_v2.py`](./problem_3_mean_of_array_after_removing_some_elements_v2.py)
- **Approach**: Sort the array and compute the trim count with `int(len(arr) * 0.05)`. Sum the elements between the two trim boundaries and divide by the number retained.
- **Time Complexity**: `O(N log N)` due to sorting.
- **Space Complexity**: `O(N)` worst-case auxiliary space for Python's sort. The summation uses `O(1)` extra space.
- **Edge Case Missed on First Attempt**: Duplicates at either boundary each occupy one position, so the loop skips exactly the required number of elements.

#### Alternative Solution (v3)

- **Solution File** — [problem_3_mean_of_array_after_removing_some_elements_v3.py](./problem_3_mean_of_array_after_removing_some_elements_v3.py)
- **Approach** — Sort the array and skip the lowest and highest five percent by index.
  Sum the retained values and divide by `len(arr) - (2 * n)`, where `n` is the number of values trimmed from each end.
- **Time Complexity** — `O(N log N)` due to sorting.
- **Space Complexity** — `O(N)` worst-case auxiliary space for Python's sort. The summation uses `O(1)` extra space.
- **Edge Case Missed on First Attempt** — Trimming by index preserves repeated values within the retained range. For 20 identical values, the denominator is 18.

## 💬 Discord Submission Command

```text
/done day11 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/11-oct/problem_1_maximum_average_subarray_i_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/11-oct/problem_2_max_sum_subarray_of_size_k.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/11-oct/problem_3_mean_of_array_after_removing_some_elements_v3.py
```
