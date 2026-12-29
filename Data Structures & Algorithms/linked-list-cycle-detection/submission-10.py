# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        distinctConfigs = 10000
        count = 0
        while count < distinctConfigs:
            if head == None or head.next == None:
                return False
            head = head.next
            count+= 1
        return True


        