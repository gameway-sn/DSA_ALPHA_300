# Day 3 · 03-dec (Thu)

**Topic**: Fast + slow pointer (two-pointer echo of Oct Day 8-10)

**DON'T REACH FOR**: Converting to array first. Pointer walk only.

## 📝 Problems & Solutions

### Problem 1: Middle of the Linked List
- **Solution File**: [`problem_1_middle_of_the_linked_list.py`](./problem_1_middle_of_the_linked_list.py)
- **Approach**: Start both pointers at `head`. Move `slow` one node and `fast` two nodes per iteration. When `fast` reaches the end, `slow` points to the middle node, or the second middle node for even lengths.
- **Time Complexity**: `O(N)` for a list with `N` nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: An empty list caused the loop to access `fast.next` when `fast` was `None`. The guard now returns `None` for that input.

### Problem 2: Nth Node from End of Linked List

- **Solution File**: [`problem_2_nth_node_from_end_of_linked_list.py`](./problem_2_nth_node_from_end_of_linked_list.py)
- **Approach**: Advance `fast` by `k - 1` nodes, returning `-1` if it reaches the tail too early.
  Then advance `fast` and `slow` together until `fast` reaches the tail. Return `slow.data`.
- **Time Complexity**: `O(N)` for a list of `N` nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: With an empty list, accessing `fast.next` raised an error. The initial guard returns `-1` for an empty list or a position below 1.

### Problem 3: Remove Nth Node from End of List

- **Solution File**: [`problem_3_remove_nth_node_from_end_of_list.py`](./problem_3_remove_nth_node_from_end_of_list.py)
- **Approach**: Count the nodes to find the target index `count - n` from the head.
  If the target is the head, return its successor. Otherwise, walk to the preceding node and update its `next` pointer to bypass the target.
- **Time Complexity**: `O(N)` for a list of `N` nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. The `pos == 0` branch handles removing the head, including when it is the only node.

#### Alternative Solution (v2)

- **Solution File**: [`problem_3_remove_nth_node_from_end_of_list_v2.py`](./problem_3_remove_nth_node_from_end_of_list_v2.py)
- **Approach**: Give `fast` a lead of `n - 1` nodes, then advance both pointers until `fast` reaches the tail. At that point `slow` is the target, and `prev` is its predecessor if it has one.
- **Time Complexity**: `O(N)` for a single pass over a list of `N` nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: The original solution already handled head removal. In v2, when `n` equals the list length, `prev` stays `None` and the method returns the old head's successor. This also covers a single-node list.

## 💬 Discord Submission Command

```text
/done day3 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/03-dec/problem_1_middle_of_the_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/03-dec/problem_2_nth_node_from_end_of_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/03-dec/problem_3_remove_nth_node_from_end_of_list.py
```
