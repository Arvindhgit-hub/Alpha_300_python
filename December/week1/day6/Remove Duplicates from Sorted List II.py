# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        d = ListNode()
        d.next = head
        list_builder = d
        cur = d.next
        dup = False
        while cur:
            dup = False
            while cur.next and cur.val == cur.next.val:
                cur = cur.next
                dup =True
            if not dup:
                list_builder.next = cur
                list_builder = cur
            cur = cur.next
        if dup: 
            list_builder.next = None
        return d.next            
