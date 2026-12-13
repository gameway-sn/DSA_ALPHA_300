# Day 12 · 12-dec (Sat)

**Topic** · LRU Cache design (classic DLL + hashmap)

**DON'T REACH FOR** · `collections.OrderedDict` (the shortcut). Build DLL + dict together.

### 1. [Design LRU Cache](problem_1_design_lru_cache.py)

**Approach** · Map keys to nodes in a doubly linked list ordered from least to most recently used. Move a node to the most recent end on a hit or update, and remove the least recent node when the cache exceeds capacity.

**Time Complexity** · `O(1)` average per `get` and `put`, amortized over dictionary growth.

**Space Complexity** · `O(C)` for capacity `C`.

**Edge Case Missed on First Attempt** · Updating an existing key increased the size and could evict another entry. Reuse the existing node, update its value, and refresh its position while keeping the same entry count.

### 2. [Move a Node to Front of DLL](problem_2_move_a_node_to_front_of_dll.py)

**Approach** · Given a node in the list, return immediately if it is already the head. Detach it by reconnecting its neighbors and update the tail if needed. Link it before the old head and update both pointers between the two nodes.

**Time Complexity** · `O(1)` per move.

**Space Complexity** · `O(1)` auxiliary space per move.

**Edge Case Missed on First Attempt** · After moving a node, backward traversal from the tail stopped at the old head. Set the old head's `prev` to the moved node so backward traversal reaches the new head.

### 3. [Delete Last Node of DLL (O(1) with tail pointer)](problem_3_delete_last_node_of_dll.py)

**Approach** · Use the tail's `prev` pointer to find the new tail and clear its `next` link. Clear both endpoints when deleting the only node, and decrement the size after each successful deletion.

**Time Complexity** · `O(1)` per deletion.

**Space Complexity** · `O(1)` auxiliary space per deletion.

**Edge Case Missed on First Attempt** · None found. The submitted code handles an empty list and resets both endpoints when deleting the only node.

### Discord Submission Command

```text
/done day12 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/12-dec/problem_1_design_lru_cache.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/12-dec/problem_2_move_a_node_to_front_of_dll.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/12-dec/problem_3_delete_last_node_of_dll.py
```
