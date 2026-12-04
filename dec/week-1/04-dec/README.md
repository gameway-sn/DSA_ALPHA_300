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

- **Solution File**: [`problem_2_linked_list_cycle_ii.py`](./problem_2_linked_list_cycle_ii.py)
- **Approach**: Advance the slow pointer one step and the fast pointer two steps until they meet or the fast pointer runs out of nodes.
  After a meeting, advance one pointer from the head and one from the meeting point at the same speed. Their next meeting is the cycle entry.
- **Time Complexity**: `O(N)` for `N` distinct reachable nodes.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: Distinct nodes with equal values must be treated as separate nodes. The code compares node identity in both phases and returns `None` for an empty or acyclic list.

### Problem 3: Happy Number (same pattern)

- **Solution File**: [`problem_3_happy_number.py`](./problem_3_happy_number.py)
- **Approach**: Apply the sum-of-squared-digits transform once to the slow value and twice to the fast value each iteration.
  Return `True` if the slow value reaches 1, or `False` if the two values meet elsewhere.
- **Time Complexity**: `O(log N)` in the usual digit-operation analysis. The initial transform scans the digits of `N`, and for the supported 32-bit inputs its result is at most 810.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. For `N = 1`, both values meet at 1 on the first iteration, so the happiness check must run before the cycle check.

## 💬 Discord Submission Command

```text
/done day4 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/04-dec/problem_1_linked_list_cycle.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/04-dec/problem_2_linked_list_cycle_ii.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/04-dec/problem_3_happy_number.py
```
