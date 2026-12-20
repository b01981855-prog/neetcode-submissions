# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        arr = [ListNode(0, head)]

        while curr:
            arr.append(curr)
            curr = curr.next

        rightMaximum = arr[-1]

        for i in range(len(arr) - 2, 0, -1):
            if rightMaximum.val > arr[i].val:
                arr[i - 1].next = rightMaximum
            else:
                rightMaximum = arr[i]

        return arr[0].next