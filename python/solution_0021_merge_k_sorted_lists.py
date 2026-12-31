# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        dummys = []
        dummy = ListNode()
        current = dummy

        for l in lists:
            if l != None:
                dummys.append(l)
        
        while dummys != []:
            idx_minimum = 0

            for i in range(1, len(dummys)):
                if dummys[i].val < dummys[idx_minimum].val:
                    idx_minimum = i

            current.next = ListNode(dummys[idx_minimum].val)
            current = current.next

            if dummys[idx_minimum].next == None:
                dummys.pop(idx_minimum)
            else:
                dummys[idx_minimum] = dummys[idx_minimum].next
        
        return dummy.next
