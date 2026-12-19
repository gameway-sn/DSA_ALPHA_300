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

#### Alternative Solution (v2)

- **Solution File** — [problem_1_selection_sort_v2.py](./problem_1_selection_sort_v2.py)
- **Approach** — For each position before the last, scan the unsorted suffix and track the index of its minimum.
  Swap the minimum into the current position and return the same list after sorting.
- **Time Complexity** — `O(N²)` comparisons in the best and worst cases.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — No failing case was identified. Empty and single-element lists skip the loop and are returned directly.

### Problem 2: Find K Smallest Elements (using selection)

- **Solution File**: [`problem_2_find_k_smallest_elements_using_selection.py`](./problem_2_find_k_smallest_elements_using_selection.py)
- **Approach**: Run the first `k` passes of selection sort. Each pass finds the smallest remaining value and swaps it into the next prefix position.
  Return a copy of the resulting sorted prefix.
- **Time Complexity**: `O(N * k)` for `N` input values.
- **Space Complexity**: `O(1)` auxiliary space excluding the `O(k)` returned list.
- **Edge Case Missed on First Attempt**: No failing case was identified for `0 <= k <= N`. With `k = 0`, the method skips all passes and returns an empty list.

### Problem 3: Sort Characters By Frequency (manual)

- **Solution File**: [`problem_3_sort_characters_by_frequency_manual.py`](./problem_3_sort_characters_by_frequency_manual.py)
- **Approach**: Count characters in a dictionary and place them into buckets by frequency. Traverse the buckets from highest to lowest frequency to build the result.
- **Time Complexity (intended)**: `O(N)` expected with independent buckets.
- **Space Complexity (intended)**: `O(N)` with independent buckets.
- **Edge Case Missed on First Attempt**: The submitted bucket initialization shares one list across all buckets, which can produce extra characters. A string such as `"aaa"` also raises `IndexError` because frequency `N` requires a bucket at index `N`. The submitted file includes the proposed fix as a comment.

#### Alternative Solution (v2)

- **Solution File**: [`problem_3_sort_characters_by_frequency_manual_v2.py`](./problem_3_sort_characters_by_frequency_manual_v2.py)
- **Approach**: Count each character and place it in an independent bucket indexed by frequency. Visit the buckets from highest to lowest frequency and join the repeated character groups.
- **Time Complexity**: `O(N)` expected for `N` characters.
- **Space Complexity**: `O(N)` auxiliary space for the counts, buckets, and string fragments.
- **Edge Case Missed on First Attempt**: With `N + 1` independent buckets, a string such as `"aaa"` fits in bucket `N` and produces only the expected characters.

#### Alternative Solution (v3)

- **Solution File** — [problem_3_sort_characters_by_frequency_manual_v3.py](./problem_3_sort_characters_by_frequency_manual_v3.py)
- **Approach** — Count each character, then selection-sort the distinct characters by descending frequency.
  Repeat each character by its count when building the result.
- **Time Complexity** — `O(N + D²)` expected for `N` input characters and `D` distinct characters.
- **Space Complexity** — `O(N + D)` including the string fragments used to assemble the result.
- **Edge Case Missed on First Attempt** — Sorting individual characters by frequency can leave equal-frequency characters interleaved. For `"abab"`, sorting distinct characters and expanding their counts produces `"aabb"`.

## Discord Submission Command

```text
/done day16 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/16-oct/problem_1_selection_sort_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/16-oct/problem_2_find_k_smallest_elements_using_selection.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/16-oct/problem_3_sort_characters_by_frequency_manual_v3.py
```
