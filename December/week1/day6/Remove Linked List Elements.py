# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        d = ListNode(next=head)
        cur = head
        prev = d
        while cur:
            nxt = cur.next
            if cur.val == val:
                prev.next = nxt
            else:
                prev = cur   
            cur = nxt
        return d.next             