class Solution:
    def countNodes(self, head: ListNode) -> int:
        count = 0
        curr = head

        while curr != None:
            count += 1
            curr = curr.next

        return count

