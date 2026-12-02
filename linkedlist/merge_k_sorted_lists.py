# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def traverse(self, head):
        cur = head
        while cur:
            print(cur.val)
            cur = cur.next

    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:

        if not lists:
            return None
        
        def merge_sorted_lists(l1, l2):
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

        def split_the_lists(left, right):
            
            if left == right:
                return lists[left]
            
            mid =  (left + right) // 2

            t1 = split_the_lists(left, mid)
            t2 = split_the_lists(mid+1, right)

            return merge_sorted_lists(t1, t2)
        
        return split_the_lists(0, len(lists)-1)

s = Solution()
lists = [[1,4,5],[1,3,4],[2,6]]

def create_linked_list(arr):
    dummy = ListNode(0)
    tail = dummy

    for val in arr:
        tail.next = ListNode(val)
        tail = tail.next

    return dummy.next

lists = [[create_linked_list(list)] for list in lists]

root = s.mergeKLists(lists)
s.traverse(root)
