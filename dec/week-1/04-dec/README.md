# Day 4 · 04-dec (Fri)

**Topic**: Cycle detection (Floyd's tortoise + hare)

**DON'T REACH FOR**: A set of visited nodes. Use two pointers and `O(1)` auxiliary space.

## 📝 Problems & Solutions

### Problem 1: Linked List Cycle

- **Solution File**: [`problem_1_linked_list_cycle.py`](./problem_1_linked_list_cycle.py)
- **Approach**: Move the slow pointer one node and the fast pointer two nodes per iteration.
  A meeting at the same node proves there is a cycle. If the fast pointer runs out of nodes, return `False`.
- **Time Complexity**: `O(N)` for `N` distinct reachable nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing input was identified in the submitted pointer logic. A single node with no successor returns `False`, and a node pointing to itself returns `True`.

#### Alternative Solution (v2)

- **Solution File**: [`problem_1_linked_list_cycle_v2.py`](./problem_1_linked_list_cycle_v2.py)
- **Approach**: Use a truthiness check to ensure the fast pointer can take two steps, while the slow pointer takes one.
  Return `True` when the pointers meet. The judge's `ListNode` uses identity for equality.
- **Time Complexity**: `O(N)` for `N` distinct reachable nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. An empty list skips the loop and returns `False`, and a self-loop makes the pointers meet on their first step.

### Problem 2: Linked List Cycle II (find start of cycle)

Awaiting submission.

### Problem 3: Happy Number (same pattern)

Awaiting submission.

## 💬 Discord Submission Command

Use this command once all three solution files are published.

```text
/done day4 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/04-dec/problem_1_linked_list_cycle.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/04-dec/problem_2_linked_list_cycle_ii.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/04-dec/problem_3_happy_number.py
```
