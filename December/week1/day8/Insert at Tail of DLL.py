class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None
        self.prev = None


class MyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def addAtTail(self, val: int) -> None:
        new_node = Node(val)
        curr = self.head

        if curr is None:
            self.head = new_node
        else:
            while curr.next is not None:
                curr = curr.next

            curr.next = new_node
            new_node.prev = curr

        self.size += 1