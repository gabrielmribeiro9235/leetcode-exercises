# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        first = head
        second = first

        for i in range(n):
            second = second.next
        
        if second == None:
            return first.next

        while second.next != None:
            first = first.next
            second = second.next

        first.next = first.next.next

        return head
