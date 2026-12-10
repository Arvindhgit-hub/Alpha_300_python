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