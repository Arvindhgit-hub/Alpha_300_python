class Solution:
    def deleteNode(self, head, x):
        if not head:
            return None
        slow = head
        fast = head
        for _ in range(x):
            fast = fast.next
        if not fast:
            head = head.next
            if head:
                head.prev = None
            return head
        while fast:
            slow = slow.next
            fast = fast.next
        if slow.prev:
            slow.prev.next = slow.next
        if slow.next:
            slow.next.prev = slow.prev
        return head