"""Structure of Linked List Node
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
"""


class Solution:
    def getKthFromLast(self, head, k):
        if head is None or k < 1:
            return -1

        slow = head
        fast = head

        for _ in range(k - 1):
            if fast.next is None:
                return -1
            fast = fast.next

        while fast.next is not None:
            fast = fast.next
            slow = slow.next

        return slow.data
