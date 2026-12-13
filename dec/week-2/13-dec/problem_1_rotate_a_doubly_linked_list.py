class Solution:
    def rotateDLL(self, head, k):
        if head is None or k < 1:
            return head

        tail = head
        length = 1
        while tail.next:
            tail = tail.next
            length += 1

        k %= length
        if k == 0:
            return head

        new_head = head
        for _ in range(k):
            new_head = new_head.next

        new_tail = new_head.prev
        new_tail.next = None
        new_head.prev = None
        tail.next = head
        head.prev = tail

        return new_head
