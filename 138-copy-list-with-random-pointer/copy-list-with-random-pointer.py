"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        mapIndex = {}
        mapIndexCopy = {}
        current = head
        index = 0
        if(head):
            currentCopy = Node(head.val)
            headCopy = currentCopy
            while(current):
                mapIndex[current] = index
                mapIndexCopy[index] = currentCopy
                current = current.next
                if(current):
                    nextCopy = Node(current.val)
                    currentCopy.next = nextCopy
                    currentCopy = currentCopy.next
                index += 1
            curr = head
            currCopy= headCopy
            while(curr and currCopy):
                if(curr.random):
                    value = mapIndex.get(curr.random)
                    rand = mapIndexCopy.get(value)
                    currCopy.random = rand
                curr = curr.next
                currCopy = currCopy.next
            return headCopy
        else:
            return None
           
            

        