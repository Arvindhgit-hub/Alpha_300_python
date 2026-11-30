# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        if not head or not head.next:
            return True
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second_half_head = self._reverse(slow.next)        
        first_p = head
        second_p = second_half_head
        is_pal = True
        while second_p:
            if first_p.val != second_p.val:
                is_pal = False
                break
            first_p = first_p.next
            second_p = second_p.next
        slow.next = self._reverse(second_half_head)
        return is_pal
    def _reverse(self, node):
        prev = None
        curr = node
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev            