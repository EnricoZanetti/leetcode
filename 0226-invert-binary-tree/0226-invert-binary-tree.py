# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:  
        if not root:
            return root

        stack = []
        stack.append(root)
    
        while len(stack) > 0:
            curr = stack.pop()

            if curr.left and curr.right:
                tmp_left = curr.left
                curr.left = curr.right
                curr.right = tmp_left
                stack.append(curr.right)
                stack.append(curr.left)
            elif not curr.left and curr.right:
                curr.left = curr.right
                stack.append(curr.left)
                curr.right = None
            elif not curr.right and curr.left:
                curr.right = curr.left
                stack.append(curr.right)
                curr.left = None

        return root
            
            
            

                