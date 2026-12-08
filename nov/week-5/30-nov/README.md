# Day 30 · 30-nov (Mon)

**Topic**: Preview — strings in Linked Lists (December bridge)

**DON'T REACH FOR**: any library imports.

## Problems & Solutions

### Problem 1: Palindrome Linked List (preview)

- **Solution File**: [problem_1_palindrome_linked_list_preview.py](./problem_1_palindrome_linked_list_preview.py)
- **Approach**: Push the nodes onto a list-backed stack in traversal order. Walk the list again and compare each value with the value popped from the stack, which visits the nodes in reverse order.
- **Time Complexity**: `O(N)` for up to two passes over the nodes.
- **Space Complexity**: `O(N)` for the stack of node references.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. An empty list returns `True` because both loops are skipped.

### Problem 2: Reverse String (one more time)

Awaiting solution.

### Problem 3: Compare Version Numbers

Awaiting solution.

## Discord Submission Command

Template pending solutions for Problems 2 and 3.

```text
/done day30 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-5/30-nov/problem_1_palindrome_linked_list_preview.py <link_to_prob_2> <link_to_prob_3>
```
