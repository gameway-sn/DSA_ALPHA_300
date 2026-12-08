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

- **Solution File**: [problem_2_remove_duplicates_from_sorted_list_ii.py](./problem_2_remove_duplicates_from_sorted_list_ii.py)
- **Approach**: Scan the sorted list with two adjacent pointers and skip each entire run of equal values. Use a dummy head to link the original nodes whose values appear exactly once. After the scan, attach the final singleton if present or terminate the result.
- **Time Complexity**: `O(N)` since the scan only advances forward.
- **Space Complexity**: `O(1)` auxiliary space, including the dummy node.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. When a duplicate run reaches the end, the final assignment clears the retained tail's link to that run.

#### Alternative Solution (v2)

- **Solution File**: [problem_2_remove_duplicates_from_sorted_list_ii_v2.py](./problem_2_remove_duplicates_from_sorted_list_ii_v2.py)
- **Approach**: Compare each node with its successor. If their values match, skip the entire run. Otherwise, append the current node to the result and advance the retained tail.
- **Time Complexity**: `O(N)` since the scan advances through each node once.
- **Space Complexity**: `O(1)` auxiliary space, including the dummy node.
- **Edge Case Missed on First Attempt**: Both versions handle trailing duplicates. This version explicitly clears the retained tail's link after the scan, which also leaves an empty result if every value repeats.

### Problem 3: Remove Linked List Elements (by value)

- **Solution File**: [problem_3_remove_linked_list_elements.py](./problem_3_remove_linked_list_elements.py)
- **Approach**: Scan the original list and link each node whose value differs from the target after the last retained node. A dummy head handles deletions at the front. Clear the final link to remove any trailing matches.
- **Time Complexity**: `O(N)` for one pass over the nodes.
- **Space Complexity**: `O(1)` auxiliary space, including the dummy node.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. When every node matches, the result is empty because the dummy remains the tail.

## Discord Submission Command

```text
/done day6 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/06-dec/problem_1_remove_duplicates_from_sorted_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/06-dec/problem_2_remove_duplicates_from_sorted_list_ii.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/06-dec/problem_3_remove_linked_list_elements.py
```
