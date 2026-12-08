class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        prev = dummy
        curr = head

        while curr:
            if curr.next and curr.val == curr.next.val:
                val = curr.val

                while curr and curr.val == val:
                    curr = curr.next

            else:
                prev.next = curr
                prev = curr
                curr = curr.next

        prev.next = None

        return dummy.next
