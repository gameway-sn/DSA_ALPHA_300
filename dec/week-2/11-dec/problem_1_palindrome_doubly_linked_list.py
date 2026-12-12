class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev


class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:

        if not head:
            return True

        last = head
        while last.next:
            last = last.next

        curr = head

        while curr != last and curr.next != last:
            if curr.val != last.val:
                return False

            curr = curr.next
            last = last.prev

        return curr.val == last.val
