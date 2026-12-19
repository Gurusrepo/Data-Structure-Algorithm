# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def inorderTraversal(self, root):

        # * first  traverse through the left 
        # * once the left node is null append the curr which is the root 
        # * then move through right 
        # * after all recursion return res 

        res = []
        self.inorder(root, res)

        return res 

    def inorder(self, root, res) :

        if root is None :
            return  
        
        self.inorder(root.left, res) 

        res.append(root.val) 

        self.inorder(root.right, res)
        