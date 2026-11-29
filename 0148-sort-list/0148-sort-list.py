# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        def mergelists(l1, l2):
            dummy = ListNode(0)
            tail = dummy

            while l1 and l2:
                if l1.val <= l2.val:
                    tail.next = l1
                    l1 = l1.next
                else:
                    tail.next = l2
                    l2 = l2.next

                tail = tail.next

            if l1:
                tail.next = l1
            
            if l2:
                tail.next = l2
            
            return dummy.next

        # find mid point
        slow = head
        fast = head
        prev = None

        if slow is None or slow.next is None:
            return slow

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        
        mid = slow
        prev.next = None

        t1 = self.sortList(head)
        t2 = self.sortList(mid)

        return mergelists(t1, t2)
