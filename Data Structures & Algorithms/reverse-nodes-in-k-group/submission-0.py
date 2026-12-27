# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Reverse Nodes in K-Group
class Solution:
    def reverseKGroup(self, head, k):
        dummy = ListNode(0, head)
        tail = dummy
        curr = head

        while curr:
            stack = []

            for _ in range(k):
                if curr is None:
                    return dummy.next

                stack.append(curr)
                curr = curr.next

            while stack:
                tail.next = stack.pop()
                tail = tail.next

            tail.next = curr

        return dummy.next