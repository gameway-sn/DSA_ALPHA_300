# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        l1 = list1
        l2 = list2
        r = ListNode()

        curr = r
        while l1 and l2:
            v1 = l1.val
            v2 = l2.val

            if v1 < v2:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next

            curr = curr.next

        if l1:
            while l1:
                curr.next = l1
                l1 = l1.next
                curr = curr.next
        else:
            while l2:
                curr.next = l2
                l2 = l2.next
                curr = curr.next

        return r.next
