# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0, head)
        previous_group = dummy

        while True:
            kth = self.getKth(previous_group, k)

            if kth == None:
                break

            next_group = kth.next
            previous, current = kth.next, previous_group.next

            while current != next_group:
                temp = current.next
                current.next = previous
                previous = current
                current = temp

            temp = previous_group.next
            previous_group.next = kth
            previous_group = temp

        return dummy.next

    def getKth(self, current, k):
        while current != None and k > 0:
            current = current.next
            k -= 1

        return current
