# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        count = 0
        curr = head
        while curr != None:
            curr = curr.next
            count += 1

        pos = count - n
        curr = head
        if pos == 0:
            return head.next

        for _ in range(pos - 1):
            curr = curr.next

        curr.next = curr.next.next

        return head
