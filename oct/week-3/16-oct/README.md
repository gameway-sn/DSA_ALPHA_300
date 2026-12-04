# Day 16 · 16-oct (Fri)

**Topic**: Selection Sort (implement from scratch)

**DON'T REACH FOR**: `.sort()`, `sorted()`, or `min()`. Scan and swap by hand.

## Problems & Solutions

### Problem 1: Selection Sort

- **Solution File**: [`problem_1_selection_sort.py`](./problem_1_selection_sort.py)
- **Approach**: For each position, scan the rest of the unsorted suffix for a smaller value. If the scan finds one, swap the smallest value into the current position.
- **Time Complexity**: `O(N²)` comparisons, including for already sorted arrays.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. When the current element is already the suffix minimum, the scan leaves `pos` at `-1` and skips the swap.

### Problem 2: Find K Smallest Elements (using selection)

- **Solution File**: [`problem_2_find_k_smallest_elements_using_selection.py`](./problem_2_find_k_smallest_elements_using_selection.py)
- **Approach**: Run the first `k` passes of selection sort. Each pass finds the smallest remaining value and swaps it into the next prefix position.
  Return a copy of the resulting sorted prefix.
- **Time Complexity**: `O(N * k)` for `N` input values.
- **Space Complexity**: `O(1)` auxiliary space excluding the `O(k)` returned list.
- **Edge Case Missed on First Attempt**: No failing case was identified for `0 <= k <= N`. With `k = 0`, the method skips all passes and returns an empty list.

### Problem 3: Sort Characters By Frequency (manual)

Awaiting submission.

## Discord Submission Command

Use this command once all three solution files are published.

```text
/done day16 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/16-oct/problem_1_selection_sort.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/16-oct/problem_2_find_k_smallest_elements_using_selection.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/16-oct/problem_3_sort_characters_by_frequency_manual.py
```
