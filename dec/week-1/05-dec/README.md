# Day 5 · 05-dec (Sat)

**Topic** — Merge sorted lists (echo of Oct Day 10 merge)

**DON'T REACH FOR** — Converting to arrays first. In-place pointer re-wiring.

## Problems & Solutions

### Problem 1 · Merge Two Sorted Lists

- **Solution** — [problem_1_merge_two_sorted_lists.py](./problem_1_merge_two_sorted_lists.py)
- **Approach** — Use a dummy head and a tail pointer. Compare the current nodes and link the smaller one to the tail, taking from the second list on ties. When one list runs out, link the remaining nodes in order and return the node after the dummy head.
- **Time Complexity** — `O(M + N)` for input lists of lengths `M` and `N`.
- **Space Complexity** — `O(1)` auxiliary space. The result reuses the input nodes.
- **Edge Case Missed on First Attempt** — First-attempt history was not provided. With one empty input, the remainder loop returns the other list. With both inputs empty, the result is `None`.

#### Alternative Solution (v2)

- **Solution** — [problem_1_merge_two_sorted_lists_v2.py](./problem_1_merge_two_sorted_lists_v2.py)
- **Approach** — Merge with a dummy head and take from the first list on ties. When either list runs out, attach the remaining chain with a single pointer assignment.
- **Time Complexity** — `O(M + N)` worst case. Attaching the remaining chain takes `O(1)` time.
- **Space Complexity** — `O(1)` auxiliary space. The result reuses the input nodes.
- **Edge Case Missed on First Attempt** — First-attempt history was not provided. With one empty input, the final assignment attaches the other list directly. With both inputs empty, it leaves the result empty.

### Problem 2 · Add Two Numbers (Linked List)

- **Solution** — [problem_2_add_two_numbers_linked_list.py](./problem_2_add_two_numbers_linked_list.py)
- **Approach** — Walk both lists from the least significant digit, adding each pair of digits and the carry. Append the sum modulo 10 behind a dummy head, then continue through any remaining digits and append a final carry if needed.
- **Time Complexity** — `O(max(M, N))` for input lists of lengths `M` and `N`.
- **Space Complexity** — `O(1)` auxiliary space and `O(max(M, N))` space for the output nodes.
- **Edge Case Missed on First Attempt** — First-attempt history was not provided. For `9 → 9` plus `1`, the carry crosses the longer list and produces `0 → 0 → 1`.

#### Alternative Solution (v2)

- **Solution** — [problem_2_add_two_numbers_linked_list_v2.py](./problem_2_add_two_numbers_linked_list_v2.py)
- **Approach** — Use one loop while either list has a digit or a carry remains. Treat missing digits as zero, append `total % 10`, and carry `total // 10` to the next iteration.
- **Time Complexity** — `O(max(M, N))` for input lists of lengths `M` and `N`.
- **Space Complexity** — `O(1)` auxiliary space and `O(max(M, N))` space for the output nodes.
- **Edge Case Missed on First Attempt** — First-attempt history was not provided. For `9` plus `9`, the loop runs once more after both lists end and appends the final `1`.

### Problem 3 · Add 1 to a Linked List Number

- **Solution** — [problem_3_add_1_to_a_linked_list_number.py](./problem_3_add_1_to_a_linked_list_number.py)
- **Approach** — Track the rightmost digit below 9 while walking the list. Increment that digit and zero the trailing 9s in place. A dummy head supplies the leading `1` when every digit is a 9.
- **Time Complexity** — `O(N)` for a list of `N` digits.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — An empty input would make the submitted stack approach pop from an empty list. The dummy head lets an empty input return `1` and handles all-9 inputs such as `9 → 9` becoming `1 → 0 → 0`.

#### Alternative Solution (v2)

- **Solution** — [problem_3_add_1_to_a_linked_list_number_v2.py](./problem_3_add_1_to_a_linked_list_number_v2.py)
- **Approach** — Reverse the list in place so the least significant digit comes first. Propagate the carry, appending a node if it outlasts the list, then reverse the list again to restore digit order.
- **Time Complexity** — `O(N)` for a list of `N` digits.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — An empty list leaves no node to read after reversal. The early return produces `1`, consistent with the original solution.

## Discord Submission Command

```text
/done day5 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/05-dec/problem_1_merge_two_sorted_lists.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/05-dec/problem_2_add_two_numbers_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/05-dec/problem_3_add_1_to_a_linked_list_number.py
```
