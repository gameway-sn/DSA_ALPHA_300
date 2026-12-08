# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        prev = head
        curr = head
        if not curr:
            return head

        while curr:
            if curr.val != prev.val:
                prev.next = curr
                prev = prev.next

            curr = curr.next

        prev.next = None

        return head
