import collections
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        
        res = []
        queue = [(root, 1)]
        res.append([root.val])

        while len(queue) > 0:
            curr, depth = queue[0]
            queue = queue[1:]

            level = []

            if curr.left:
                level.append(curr.left.val)
                queue.append((curr.left, depth + 1))
            if curr.right:
                level.append(curr.right.val)
                queue.append((curr.right, depth + 1)) 

            if level:
                if len(res) == (depth+1):
                    res[depth].extend(level)
                else:    
                    res.append(level)

        return res
        
        