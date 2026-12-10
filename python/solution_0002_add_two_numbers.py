# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        current = dummy

        carry = 0
        while l1 != None or l2 != None:
            if l1 != None and l2 != None:
                val = l1.val + l2.val
                if carry != 0:
                    val += carry
                    carry = 0
                if val >= 10:
                    carry = round((val - val % 10) / 10)
                    val %= 10
                current.next = ListNode(val)
                current = current.next
                l1 = l1.next
                l2 = l2.next
            elif l1 != None:
                val = l1.val
                if carry != 0:
                    val += carry
                    carry = 0
                if val >= 10:
                    carry = round((val - val % 10) / 10)
                    val %= 10
                current.next = ListNode(val)
                current = current.next
                l1 = l1.next
            elif l2 != None:
                val = l2.val
                if carry != 0:
                    val += carry
                    carry = 0
                if val >= 10:
                    carry = round((val - val % 10) / 10)
                    val %= 10
                current.next = ListNode(val)
                current = current.next
                l2 = l2.next
        if carry != 0:
            current.next = ListNode(carry)

        return dummy.next
