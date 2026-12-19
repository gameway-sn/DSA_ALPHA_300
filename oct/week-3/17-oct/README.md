# Day 17 · 17-oct (Sat)

**Topic** — Insertion Sort (implement from scratch)

**DON'T REACH FOR** — `.sort()`, `sorted()`, or `bisect.insort()`. Shift and insert by hand.

## Problems & Solutions

### Problem 1 — Insertion Sort

- **Solution File** — [problem_1_insertion_sort.py](./problem_1_insertion_sort.py)
- **Approach** — Take each element in turn as the key and shift larger elements in the sorted prefix one position to the right.
  Insert the key into the gap and return the original list.
- **Time Complexity** — `O(N²)` worst case and `O(N)` on an already sorted list.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — No earlier attempt was supplied. Equal elements keep their relative order because the loop shifts only values strictly greater than the key.

### Problem 2 — Insertion Sort on Nearly-Sorted Array

Awaiting submission.

### Problem 3 — Sort Array with 3 Elements (0,1,2)

- **Solution File** — [problem_3_sort_array_with_3_elements_0_1_2.py](./problem_3_sort_array_with_3_elements_0_1_2.py)
- **Approach** — Use insertion sort to arrange the zeros, ones, and twos in place. For each key, shift larger values right within the sorted prefix and insert the key into the gap.
- **Time Complexity** — `O(N²)` worst case and `O(N)` for an already sorted list.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — A zero can move all the way to index zero. For `[2, 2, 0]`, the result in place is `[0, 2, 2]`.

## Discord Submission Command

Use this command once all three solution files are published.

```text
/done day17 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/17-oct/problem_1_insertion_sort.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/17-oct/problem_2_insertion_sort_on_nearly_sorted_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-3/17-oct/problem_3_sort_array_with_3_elements_0_1_2.py
```
