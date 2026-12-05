''' structure of linked list Node
class Node:
    def __init__(self, data):   # data -> value stored in node
        self.data = data
        self.next = None
'''


class Solution:
    def addOne(self, head):
        if head is None:
            return Node(1)

        def reverse(ll):
            prev = None
            curr = ll

            while curr:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            return prev

        carry = 1
        head_r = reverse(head)
        curr = head_r

        while carry:
            summ = (curr.data + carry) % 10
            carry = (curr.data + carry) // 10
            curr.data = summ

            if curr.next:
                curr = curr.next
            elif carry:
                new_node = Node(0)
                curr.next = new_node
                curr = curr.next

        return reverse(head_r)
