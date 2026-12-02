class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = Node()
        self.size = 0
    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        count = 0
        self.curr = self.head.next
        while count < index:
            self.curr = self.curr.next
            count+=1
        
        return self.curr.val

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

        

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size:
            return
        if index < 0:
            index = 0
        
        curr = self.head
        for _ in range(index):
            curr = curr.next
        
        temp  = curr.next
        new_node = Node(val)
        new_node.next = temp
        curr.next = new_node

        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index >= self.size or index < 0:
            return
        
        curr = self.head
        for _ in range(index):
            curr = curr.next

        curr.next = curr.next.next

        self.size -= 1

        



# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)

