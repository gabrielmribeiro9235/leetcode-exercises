# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head == None or head.next == None:
            return head
        
        dummy = ListNode()
        current = dummy

        while head != None and head.next != None:
            new_head = head.next.next
            current.next = head.next
            current = current.next
            current.next = head
            current = current.next
            head = new_head
        
        current.next = head

        return dummy.next
