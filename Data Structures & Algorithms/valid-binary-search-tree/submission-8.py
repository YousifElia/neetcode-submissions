# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node, mini, maxi):
            if node is None:
                return True

            if node.left is not None:
                if node.left.val >= node.val:
                    return False
            
            if node.right is not None:
                if node.right.val <= node.val:
                    return False
            
            if not dfs(node.left, mini, node.val):
                return False
            
            if not dfs(node.right, node.val, maxi):
                return False
            
            if node.val <= mini or node.val >= maxi:
                return False

            return True
        return dfs(root, float('-inf'), float('inf'))

# run dfs on each the tree and check if l < root || r > root 
