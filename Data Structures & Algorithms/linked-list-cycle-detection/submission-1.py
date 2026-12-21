# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        prev = None
        current = head

        while current:
            prev = current
            current = current.next
            if current == prev:
                return True
            if current is None or current.next is None:
                break
            else:
                current.next = current.next.next

        return False