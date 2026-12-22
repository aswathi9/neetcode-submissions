# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(root,subroot):
            if not root and not subroot:
                return True
            if not root or not subroot:
                return False
            if root.val!=subroot.val:
                return False
            else:
                return dfs(root.left,subroot.left) and dfs(root.right,subroot.right)
        if not subRoot:
            return True
        elif not root:
            print('Returning false here')
            return False
        if root.val==subRoot.val:
            if(dfs(root,subRoot)):
                return True
        return self.isSubtree(root.left,subRoot) or                   self.isSubtree(root.right,subRoot)

        
        
