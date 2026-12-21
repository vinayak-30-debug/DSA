# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Reversing LL in a given range
class Solution(object):
    def reverseBetween(self, head, left, right):
        dummy = ListNode(0)
        dummy.next = head
        previous = dummy
        for _ in range(left-1):
            previous = previous.next
        current = previous.next
        for _ in range((right-left)):
            to_move = current.next
            current.next = to_move.next
            to_move.next = previous.next
            previous.next = to_move
        return dummy.next























