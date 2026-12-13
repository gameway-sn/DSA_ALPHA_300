class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, val):
        new_node = Node(val)

        if not self.head:
            self.head = self.tail = new_node
            return new_node

        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node
        return new_node

    def moveToFront(self, node):
        if not node.prev:
            return self.head

        previous = node.prev
        previous.next = node.next
        if node.next:
            node.next.prev = previous
        else:
            self.tail = previous

        node.next = self.head
        node.prev = None
        self.head.prev = node
        self.head = node
        return self.head

    def printList(self):
        curr = self.head
        while curr:
            print(curr.val, end=" <-> ")
            curr = curr.next
        print("None")


if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.append(10)
    dll.append(20)
    n3 = dll.append(30)
    dll.append(40)

    dll.moveToFront(n3)
    dll.printList()
    # Expected: 30 <-> 10 <-> 20 <-> 40 <-> None
