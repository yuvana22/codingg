# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        l=[]
        def fun(root):
            if root is None:
                return 
            l.append(root.val)
            fun(root.left)
            fun(root.right)
        fun(root)
        return l
        