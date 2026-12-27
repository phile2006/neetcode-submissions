# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p_path = []
        q_path = []
        cur_path = []
        ret = root

        def dfs(n):
            if n is None:
                return
            cur_path.append(n)
            if n is q:
                q_path.extend(cur_path)
            if n is p:
                p_path.extend(cur_path)
            dfs(n.left)
            dfs(n.right)
            cur_path.pop()
        
        dfs(root)

        for a, b in zip(p_path, q_path):
            if a is not b:
                break
            ret = a
        return ret