# Day 8 · 08-dec (Tue)

**Topic**: Build a doubly linked list (Node with prev + next)

**DON'T REACH FOR**: collections.deque (even though a deque IS a DLL — you must build it).

## Problems & Solutions

### Problem 1: Design Doubly Linked List

- **Solution File**: [problem_1_design_doubly_linked_list.py](./problem_1_design_doubly_linked_list.py)
- **Approach**: Store the head and size, and keep both `prev` and `next` on each node. Walk from the head for indexed operations, then update both neighboring links during insertion or deletion. Head and tail insertion delegate to indexed insertion.
- **Time Complexity**: `O(1)` for head insertion. Lookup, indexed insertion, indexed deletion, and tail insertion take `O(N)` in the worst case.
- **Space Complexity**: `O(N)` for the stored nodes and `O(1)` auxiliary space per operation.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. Deleting the only node clears the head and resets the size to zero.

### Problem 2: Insert at Head of DLL

- **Solution File**: [problem_2_insert_at_head_of_dll.py](./problem_2_insert_at_head_of_dll.py)
- **Approach**: Link the new node to the current head and update the old head's back link if it exists. Assign the new head and increment the size.
- **Time Complexity**: `O(1)` since the operation updates a fixed number of links.
- **Space Complexity**: `O(1)` auxiliary space, with one new list node per insertion.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. In an empty list, the new head has no neighbors and the size becomes one.

### Problem 3: Insert at Tail of DLL

Awaiting solution.

## Discord Submission Command

Template pending the solution for Problem 3.

```text
/done day8 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/08-dec/problem_1_design_doubly_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/08-dec/problem_2_insert_at_head_of_dll.py <link_to_prob_3>
```
