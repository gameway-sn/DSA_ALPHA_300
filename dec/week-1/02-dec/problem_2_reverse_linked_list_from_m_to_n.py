class Solution(object):
    def reversePartialList(self, head, m, n):
        dummy = ListNode(0)
        dummy.next = head

        prev = dummy

        for _ in range(m - 1):
            prev = prev.next

        curr = prev.next

        for _ in range(n - m):
            temp = curr.next
            curr.next = temp.next
            temp.next = prev.next
            prev.next = temp

        return dummy.next

