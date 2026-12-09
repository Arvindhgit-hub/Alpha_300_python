def printDLL(head):
    curr = head
    tail = None
    while curr:
        print(curr.data, end=" ")
        tail = curr
        curr = curr.next
    print()
    while tail:
        print(tail.data, end=" ")
        tail = tail.prev