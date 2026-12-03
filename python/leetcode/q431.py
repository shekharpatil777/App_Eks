"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Node') -> 'Node':
        if not head:
            return None
        
        curr = head
        while curr:
            if curr.child:
                # 1. Locate the tail of the child sub-list
                child_tail = curr.child
                while child_tail.next:
                    child_tail = child_tail.next
                
                # 2. Connect child tail to curr.next (if curr.next exists)
                if curr.next:
                    child_tail.next = curr.next
                    curr.next.prev = child_tail
                
                # 3. Connect curr to curr.child
                curr.next = curr.child
                curr.child.prev = curr
                
                # 4. Clear the child pointer
                curr.child = None
            
            curr = curr.next
            
        return head