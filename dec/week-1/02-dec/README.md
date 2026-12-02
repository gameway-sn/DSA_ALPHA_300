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

## 💬 Discord Submission Command
```text
/done day2 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/02-dec/problem_1_reverse_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/02-dec/problem_2_reverse_linked_list_from_m_to_n.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-1/02-dec/problem_3_print_linked_list_in_reverse.py
```
