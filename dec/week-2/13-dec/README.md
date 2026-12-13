# Day 13 · 13-dec (Sun)

**Topic** · Advanced DLL operations

**DON'T REACH FOR** · Shortcuts via arrays or stacks.

### 1. [Rotate a Doubly Linked List](problem_1_rotate_a_doubly_linked_list.py)

**Approach** · Find the tail and count the nodes, then reduce the left rotation modulo the length. Split the list at the new head and connect the old tail to the old head by updating both links.

**Time Complexity** · `O(N)` for a list of `N` nodes.

**Space Complexity** · `O(1)` auxiliary space.

**Edge Case Missed on First Attempt** · A rotation larger than the list length advanced past the tail and tried to read `None.next`. Return early for an empty list and reduce positive rotations modulo the length.

### 2. Clone Doubly Linked List with Random Pointer

Solution pending.

### 3. Reverse DLL in Groups of K

Solution pending.

### Discord Submission Command

Replace the two placeholders once the remaining solutions are published.

```text
/done day13 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/13-dec/problem_1_rotate_a_doubly_linked_list.py <link_to_prob_2> <link_to_prob_3>
```
