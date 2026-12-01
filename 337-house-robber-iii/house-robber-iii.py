# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: TreeNode | None) -> int:
        rob_amount, skip_amount = self.fun(root)
        return max(rob_amount, skip_amount)

    def fun(self, root):
        if root is None:
            return 0, 0
        left_rob, left_skip = self.fun(root.left)
        right_rob, right_skip = self.fun(root.right)

        skip_amount = max(left_rob,left_skip) + max(right_rob,right_skip)
        rob_amount = root.val + left_skip + right_skip
        return rob_amount, skip_amount

        
