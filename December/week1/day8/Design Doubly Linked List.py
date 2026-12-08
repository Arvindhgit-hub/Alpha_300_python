class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None
        self.prev = None

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0
        

    def get(self, index: int) -> int:
        if index >= self.size or index < 0:
            return -1

        curr = self.head
        for _ in range(index):
            curr = curr.next

        return curr.val
        

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)
        

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size or index < 0:
            return

        new_node = Node(val)

        if index == 0:
            new_node.next = self.head
            if self.head:
                self.head.prev = new_node

            self.head = new_node
        else:
            curr = self.head
            for _ in range(index - 1):
                curr = curr.next

            new_node.next = curr.next
            new_node.prev = curr

            if curr.next:
                curr.next.prev = new_node

            curr.next = new_node

        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index >= self.size or index < 0:
            return

        curr = self.head
        for _ in range(index):
            curr = curr.next

        prev = curr.prev
        if prev:
            prev.next = curr.next
        else:
            self.head = curr.next
        if curr.next:
            curr.next.prev = prev

        self.size -= 1


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)