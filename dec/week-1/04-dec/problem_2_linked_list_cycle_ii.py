# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: "ListNode | None") -> "ListNode | None":
        slow = head
        fast = head

        detect = None
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                detect = slow
                break

        if detect is None:
            return None

        p = head
        while p is not detect:
            p = p.next
            detect = detect.next

        return detect
