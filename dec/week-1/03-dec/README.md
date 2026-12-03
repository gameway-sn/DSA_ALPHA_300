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

Awaiting submission.

### Problem 3: Remove Nth Node from End of List

- **Solution File**: [`problem_3_remove_nth_node_from_end_of_list.py`](./problem_3_remove_nth_node_from_end_of_list.py)
- **Approach**: Count the nodes to find the target index `count - n` from the head.
  If the target is the head, return its successor. Otherwise, walk to the preceding node and update its `next` pointer to bypass the target.
- **Time Complexity**: `O(N)` for a list of `N` nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. The `pos == 0` branch handles removing the head, including when it is the only node.

## 💬 Discord Submission Command

Use this command once all three solution files are published.

```text
/done day3 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/03-dec/problem_1_middle_of_the_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/03-dec/problem_2_nth_node_from_end_of_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/03-dec/problem_3_remove_nth_node_from_end_of_list.py
```
