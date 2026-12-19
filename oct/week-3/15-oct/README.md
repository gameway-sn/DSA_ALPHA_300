# Day 15 · 15-oct (Thu)

**Topic**: Bubble Sort (implement from scratch)

**DON'T REACH FOR**: `.sort()` or `sorted()`. Implement bubble sort with nested loops.

## Problems & Solutions

### Problem 1: Bubble Sort

- **Solution File** — [problem_1_bubble_sort.py](./problem_1_bubble_sort.py)
- **Approach** — Compare adjacent values and swap out-of-order pairs in place. Each pass moves the largest remaining value to the end of the unsorted prefix.
  Shorten the next pass by one position and stop early when a pass makes no swaps.
- **Time Complexity** — `O(N²)` in the worst case and `O(N)` for an already sorted list.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — No earlier attempt was supplied. Empty and single-element lists return without any comparisons.

### Problem 2: Bubble Sort with Early-Exit Optimization

- **Solution File**: [`problem_2_bubble_sort_with_early_exit_optimization.py`](./problem_2_bubble_sort_with_early_exit_optimization.py)
- **Approach**: Scan adjacent pairs and swap any pair that is out of order. Repeat until a full pass makes no swaps, then return the original list in sorted order.
- **Time Complexity**: `O(N²)` worst case and `O(N)` best case.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. An already sorted list returns after one pass, and empty and single-element lists require no comparisons.

#### Alternative Solution (v2)

- **Solution File**: [`problem_2_bubble_sort_with_early_exit_optimization_v2.py`](./problem_2_bubble_sort_with_early_exit_optimization_v2.py)
- **Approach**: Each pass places the largest remaining value at the end of the unsorted prefix. Shorten the next pass by one position and stop when a pass makes no swaps.
- **Time Complexity**: `O(N²)` worst case and `O(N)` best case.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. An already sorted list still exits after the first pass.

### Problem 3: Sort Array By Parity (using bubble)

- **Solution File**: [`problem_3_sort_array_by_parity_using_bubble.py`](./problem_3_sort_array_by_parity_using_bubble.py)
- **Approach**: Swap adjacent pairs when an odd value precedes an even value. Shorten each pass by one position and stop after a pass with no swaps.
  Values of the same parity keep their original order.
- **Time Complexity**: `O(N²)` worst case and `O(N)` best case.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: The submitted debug print emitted output for every comparison. Arrays already partitioned by parity exit after one pass without swaps.

#### Alternative Solution (v2)

- **Solution File** — [problem_3_sort_array_by_parity_using_bubble_v2.py](./problem_3_sort_array_by_parity_using_bubble_v2.py)
- **Approach** — Swap adjacent odd-even pairs in place so even values move left. Shorten each pass and stop when a pass makes no swaps.
  Values of the same parity keep their original order.
- **Time Complexity** — `O(N²)` worst case and `O(N)` best case.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — An already partitioned input such as `[2, 4, 3, 1]` returns after one pass without swaps or debug output.

## Discord Submission Command

```text
/done day15 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/15-oct/problem_1_bubble_sort.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/15-oct/problem_2_bubble_sort_with_early_exit_optimization.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/15-oct/problem_3_sort_array_by_parity_using_bubble_v2.py
```
