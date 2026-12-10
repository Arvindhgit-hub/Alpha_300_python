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