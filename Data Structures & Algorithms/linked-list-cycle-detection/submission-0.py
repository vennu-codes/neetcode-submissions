# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if head is None or head.next is None:
            return False

        ans = False

        slow = head
        fast = head.next.next
        while slow is not None and fast is not None:
            if slow == fast:
                ans = True
                break
            slow = slow.next
            fast = fast.next.next if fast.next is not None else None
        
        return ans




        