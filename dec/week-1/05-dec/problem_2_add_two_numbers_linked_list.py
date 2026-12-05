# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carry = 0

        r = ListNode()
        curr = r

        while l1 and l2:
            v1 = l1.val
            v2 = l2.val

            summ = (v1 + v2 + carry) % 10
            new_node = ListNode()
            new_node.val = summ
            carry = (v1 + v2 + carry) // 10

            curr.next = new_node
            l1 = l1.next
            l2 = l2.next
            curr = curr.next

        l = None

        if l1:
            l = l1
        elif l2:
            l = l2

        while carry > 0 or l:
            if l:
                summ = (l.val + carry) % 10
                carry = (l.val + carry) // 10
                l = l.next
            else:
                summ = carry % 10
                carry = carry // 10

            new_node = ListNode()
            new_node.val = summ
            curr.next = new_node
            curr = curr.next

        return r.next
