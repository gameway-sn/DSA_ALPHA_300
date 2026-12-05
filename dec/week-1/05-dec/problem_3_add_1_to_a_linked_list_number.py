''' structure of linked list Node
class Node:
    def __init__(self, data):   # data -> value stored in node
        self.data = data
        self.next = None
'''


class Solution:
    def addOne(self, head):
        dummy = Node(0)
        dummy.next = head
        last_non_nine = dummy
        curr = head

        while curr:
            if curr.data != 9:
                last_non_nine = curr
            curr = curr.next

        last_non_nine.data += 1
        curr = last_non_nine.next
        while curr:
            curr.data = 0
            curr = curr.next

        if dummy.data:
            return dummy
        return head
