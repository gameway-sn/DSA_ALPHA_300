# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        curr = head
        dummy = ListNode()
        prev = dummy
        while curr:
            if curr.val != val:
                prev.next = curr
                prev = curr

            curr = curr.next

        prev.next = None
        return dummy.next
