# Day 2 · 02-dec (Wed)

**Topic**: Traversal + reversal (echo of Oct array reverse)  
**DON'T REACH FOR**: `No library helpers. Pointer manipulation only.`

---

## 📝 Problems & Solutions

### Problem 1: Reverse Linked List
- **Solution File**: [`problem_1_reverse_linked_list.py`](./problem_1_reverse_linked_list.py)
- **Approach**:
  Iteratively reverse the singly linked list in-place using three pointers: `prev` (initially `None`), `curr` (initially `head`), and `temp`. At each step, save `curr.next` in `temp`, point `curr.next` back to `prev`, advance `prev = curr`, and move `curr = temp`. When `curr` becomes `None`, `prev` is the new head.
- **Time Complexity**: `O(N)` where `N` is the number of nodes in the linked list.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Empty list (`head is None`) and single-node list, handled cleanly by `if not head: return head` and the `while curr != None:` loop terminating with `prev` pointing to the single node.

---

### Problem 2: Reverse Linked List from M to N
- **Solution File**: [`problem_2_reverse_linked_list_from_m_to_n.py`](./problem_2_reverse_linked_list_from_m_to_n.py)
- **Approach**:
  Use a `dummy` node pointing to `head` and advance `prev` by `m - 1` steps to land right before position `m`, with `curr = prev.next`. Then perform `n - m` in-place head-insertion steps: detach `temp = curr.next`, link `curr.next = temp.next`, and insert `temp` right after `prev` (`temp.next = prev.next; prev.next = temp`).
- **Time Complexity**: `O(N)` where `N` is the number of nodes in the linked list (single pass).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Reversing starting from `m = 1` (changing `head` itself), which is handled cleanly by using the `dummy` node and returning `dummy.next`, as well as `m == n` where `range(0)` performs zero swaps.

---

### Problem 3: Print Linked List in Reverse
- **Solution File**: [`problem_3_print_linked_list_in_reverse.py`](./problem_3_print_linked_list_in_reverse.py)
- **Approach**:
  Traverse the linked list from `llist` using `curr` and push each `curr.data` onto a stack `stk`. Once traversal finishes, pop and print elements from `stk` until it is empty, outputting the node values in reverse order without modifying the list.
- **Time Complexity**: `O(N)` where `N` is the number of nodes in the linked list (one pass to push, one pass to pop).
- **Space Complexity**: `O(N)` for the auxiliary stack `stk`.
- **Edge Case Missed on First Attempt**:
  Empty linked list (`llist is None`), where both `while` loops skip cleanly and nothing is printed.

---

## 💬 Discord Submission Command
```text
/done day2 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/02-dec/problem_1_reverse_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/02-dec/problem_2_reverse_linked_list_from_m_to_n.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/02-dec/problem_3_print_linked_list_in_reverse.py
```

