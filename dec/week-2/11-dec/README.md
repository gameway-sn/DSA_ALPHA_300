# Day 11 · 11-dec (Fri)

**Topic**: DLL two-pointer (echo of Oct Day 8 palindrome on arrays)

**DON'T REACH FOR**: No array conversion. Use head + tail pointers.

## Problems & Solutions

### Problem 1: Palindrome Doubly Linked List

- **Solution File**: [problem_1_palindrome_doubly_linked_list.py](./problem_1_palindrome_doubly_linked_list.py)
- **Approach**: Walk from the head to find the tail. Compare values from both ends and move inward using `next` and `prev`. The final comparison checks the middle pair for even-length lists.
- **Time Complexity**: `O(N)` to find the tail and compare the pairs.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. A two-node list skips the loop, so the final comparison must check both values.

### Problem 2: Find Pairs with Given Sum in Sorted DLL

Solution pending.

### Problem 3: Find Triplet with Given Sum in Sorted DLL

Solution pending.

## Discord Submission Command

Complete this command once problems 2 and 3 have been submitted.

```text
/done day11 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/11-dec/problem_1_palindrome_doubly_linked_list.py <problem_2_link> <problem_3_link>
```
