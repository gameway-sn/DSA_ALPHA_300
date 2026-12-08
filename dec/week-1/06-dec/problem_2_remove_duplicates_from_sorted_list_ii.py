# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head

        prev = head
        curr = head.next
        head_2 = ListNode()
        curr_2 = head_2
        while curr:
            if prev.val == curr.val:
                while curr and prev.val == curr.val:
                    curr = curr.next
            else:
                curr_2.next = prev
                curr_2 = curr_2.next

            prev = curr
            if curr:
                curr = curr.next

        curr_2.next = prev

        return head_2.next
