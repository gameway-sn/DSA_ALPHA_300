# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        fast = head
        slow = head

        for _ in range(n - 1):
            fast = fast.next

        prev = None
        while fast.next is not None:
            fast = fast.next
            prev = slow
            slow = slow.next

        if prev is None:
            return head.next

        prev.next = slow.next
        return head
