# Day 12 · 12-dec (Sat)

**Topic** · LRU Cache design (classic DLL + hashmap)

**DON'T REACH FOR** · `collections.OrderedDict` (the shortcut). Build DLL + dict together.

### 1. Design LRU Cache

Solution pending.

### 2. [Move a Node to Front of DLL](problem_2_move_a_node_to_front_of_dll.py)

**Approach** · Given a node in the list, return immediately if it is already the head. Detach it by reconnecting its neighbors and update the tail if needed. Link it before the old head and update both pointers between the two nodes.

**Time Complexity** · `O(1)` per move.

**Space Complexity** · `O(1)` auxiliary space per move.

**Edge Case Missed on First Attempt** · After moving a node, backward traversal from the tail stopped at the old head. Set the old head's `prev` to the moved node so backward traversal reaches the new head.

### 3. Delete Last Node of DLL (O(1) with tail pointer)

Solution pending.

### Discord Submission Command

Replace the two placeholders with the corresponding GitHub links once those solutions are published.

```text
/done day12 <link_to_prob_1> https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/12-dec/problem_2_move_a_node_to_front_of_dll.py <link_to_prob_3>
```
