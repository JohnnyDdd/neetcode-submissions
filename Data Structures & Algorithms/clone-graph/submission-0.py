"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None
        dictionary = {}
        
        def dfs():
            stack = [node]
            while stack:
                cur = stack.pop()
                if not dictionary.get(cur):
                    dictionary[cur] = Node(cur.val, None)
                    if cur.neighbors:
                        for n in cur.neighbors:
                            stack.append(n)
        dfs()
        for i in dictionary.keys():
            if i.neighbors:
                for n in i.neighbors:
                    dictionary[i].neighbors.append(dictionary[n])

        return dictionary[node]