# Day 6 · 06-dec (Sun)

**Topic**: Delete / remove nodes  
**DON'T REACH FOR**: Any shortcut via list conversion.

## Problems & Solutions

### Problem 1: Remove Duplicates from Sorted List

- **Solution File**: [problem_1_remove_duplicates_from_sorted_list.py](./problem_1_remove_duplicates_from_sorted_list.py)
- **Approach**: Scan the sorted list with `curr` and track the last retained node with `prev`. Link a node when its value differs from the last retained value. Set the retained tail's `next` to `None` after the scan.
- **Time Complexity**: `O(N)` for a single pass over the nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. An empty list returns immediately. If the list ends in duplicates, clearing the retained tail's `next` removes the trailing copies.

### Problem 2: Remove Duplicates from Sorted List II (all occurrences)

Awaiting solution.

### Problem 3: Remove Linked List Elements (by value)

Awaiting solution.

## Discord Submission Command

Template pending solutions for Problems 2 and 3.

```text
/done day6 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/06-dec/problem_1_remove_duplicates_from_sorted_list.py <link_to_prob_2> <link_to_prob_3>
```
