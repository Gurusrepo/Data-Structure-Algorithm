# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def buildTree(self, inorder, postorder):

        hashmap = {}

        for i in range(len(inorder)):
            hashmap[inorder[i]] = i 
        

        return self.binaryTree(hashmap, postorder, len(postorder)-1, 0, inorder, 0, len(inorder)-1) 

    def binaryTree(self, hashmap, postorder, postStart, postEnd, inorder, inStart, inEnd):

        if postStart < postEnd or inStart > inEnd :
            return None 
        
        treeStart = postorder[postStart]
        root = TreeNode(treeStart)  

        index = hashmap[treeStart] 

        start_len = inEnd - index

        root.right = self.binaryTree(hashmap, postorder, postStart-1, postStart-start_len, inorder, index+1, inEnd)

        root.left = self.binaryTree(hashmap, postorder,  postStart-start_len-1 , postEnd, inorder, inStart, index-1)
 
        
        return root