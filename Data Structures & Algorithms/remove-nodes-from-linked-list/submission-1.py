# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse_list(head):
            prev = None
            curr = head

            while curr is not None: # Logic to reverse linked list
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            return prev

        if head is None:
            return None

        head = reverse_list(head)

        rightMaximum = head.val # The head is now the last node
        prev = head
        curr = head.next

        while curr is not None:
            if curr.val < rightMaximum: # Check if value to left is less than prev
                prev.next = curr.next # Change next value to prev, shifting left
            else:
                rightMaximum = curr.val # otherwise leave unchanged
                prev = curr

            curr = curr.next # Step to next value

        return reverse_list(head)