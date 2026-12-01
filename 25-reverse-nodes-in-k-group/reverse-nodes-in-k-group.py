# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKNodes(self,prehead,k):
        temp = prehead.next
        length = 0
        while temp:
            length += 1
            temp = temp.next
        if length < k:
            return prehead
        current = prehead.next
        pre = None
        after = None
        for i in range(k):
            if current:
                after = current.next
                current.next = pre
                pre = current
                current = after
        prehead.next.next = current
        prehead.next = pre
        return prehead

    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        Dummy = ListNode(0,head)
        now = Dummy
        while now:
            now = self.reverseKNodes(now,k)
            for i in range(k):
                if now:
                    now = now.next
        return Dummy.next
        