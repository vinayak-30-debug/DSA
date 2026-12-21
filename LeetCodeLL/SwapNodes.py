# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
#Swapping Nodes in pairs
class Solution(object):
    def swapPairs(self, head):
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        first = prev.next
        while first and first.next is not None:
            second = first.next
            prev.next = second
            first.next = second.next
            second.next = first
            prev = first
            first = first.next 
        return dummy.next































