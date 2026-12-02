# Day 1 · 01-dec (Tue)

**Topic**: Build a singly linked list (Node class + operations)  
**DON'T REACH FOR**: `collections.deque — the whole month is about building the LL yourself. Define class Node, class LinkedList by hand.`

---

## 📝 Problems & Solutions

### Problem 1: Design Singly Linked List
- **Solution File**: [`problem_1_design_singly_linked_list.py`](./problem_1_design_singly_linked_list.py)
- **Approach**:
  Implement a singly linked list using a `Node` class and a sentinel/dummy `head` node with a tracked `size` counter. `get(index)` walks `index` steps from `head.next`, `addAtIndex(index, val)` walks to the predecessor node and splices in a `Node(val)`, `deleteAtIndex(index)` bypasses `curr.next`, and `addAtHead`/`addAtTail` delegate to `addAtIndex(0, val)` and `addAtIndex(self.size, val)`.
- **Time Complexity**: `O(1)` for `addAtHead`; `O(N)` for `get`, `addAtTail`, `addAtIndex`, and `deleteAtIndex` where `N` is the current list size.
- **Space Complexity**: `O(N)` for storing `N` nodes in the linked list (`O(1)` auxiliary space per operation).
- **Edge Case Missed on First Attempt**:
  Handling negative indices in `addAtIndex` (clamping `index < 0` to `0`) and guarding against out-of-bounds indices (`index >= self.size` or `index < 0` in `get`/`deleteAtIndex`, and `index > self.size` in `addAtIndex`).

---

### Problem 2: Count Nodes in a Linked List
- **Solution File**: [`problem_2_count_nodes_in_a_linked_list.py`](./problem_2_count_nodes_in_a_linked_list.py)
- **Approach**:
  Initialize `count = 0` and a pointer `curr = head`. Traverse the linked list while `curr != None`, incrementing `count` by `1` and advancing `curr = curr.next` at each node, then return `count`.
- **Time Complexity**: `O(N)` where `N` is the number of nodes in the linked list.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Empty linked list (`head is None`), where the `while curr != None:` loop does not execute and `0` is returned cleanly.

---

### Problem 3: Insert at Head of Linked List
- **Solution File**: [`problem_3_insert_at_head_of_linked_list.py`](./problem_3_insert_at_head_of_linked_list.py)
- **Approach**:
  Create a new node `new_node = Node(x)`, point `new_node.next` to the current `head`, update `head = new_node`, and return `head`.
- **Time Complexity**: `O(1)` (constant-time pointer re-wiring).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Empty linked list (`head is None`), where `new_node.next` becomes `None` and `new_node` becomes the new single-node `head`.

---

## 💬 Discord Submission Command
```text
/done day1 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/01-dec/problem_1_design_singly_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/01-dec/problem_2_count_nodes_in_a_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/01-dec/problem_3_insert_at_head_of_linked_list.py
```

