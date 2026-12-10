# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res=[root.val]
        
        
        def dfs(root): 
            if not root:
                return 0
            
            leftVal = dfs(root.left)
            rightVal = dfs(root.right)

            if root.val > res[0]:
                res[0] = root.val

            if leftVal+rightVal+root.val > res[0]:
                res[0] = leftVal+rightVal+root.val
            

            split = max(0, max(leftVal, rightVal))

            return root.val + split

        if dfs(root) > res[0]:
            return dfs(root)
        else:
            return res[0]


