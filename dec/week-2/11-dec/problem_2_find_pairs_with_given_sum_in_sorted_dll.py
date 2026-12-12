class Solution:
    def givenSumPairs(self, head, target):
        r = []

        if not head:
            return r

        curr = head
        tail = head

        while tail.next:
            tail = tail.next

        while curr != tail and curr != tail.next:
            x = curr.data
            y = tail.data

            if x + y == target:
                r.append([x, y])
                curr = curr.next
                tail = tail.prev

            elif x + y < target:
                curr = curr.next

            else:
                tail = tail.prev

        return r
