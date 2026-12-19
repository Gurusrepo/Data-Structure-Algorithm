# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def buildTree(self, preorder, inorder):

        hashmap = {} 
       

        for i in range(len(inorder)):
            hashmap[inorder[i]] = i  
        

        return self.binaryTree(preorder ,0, len(preorder)-1, inorder, 0, len(inorder)-1, hashmap) 

        
    
    def binaryTree(self, preorder ,preStart, preEnd, inorder, inStart, inEnd, hashmap):

        if preStart > preEnd or inStart > inEnd :
            return None 
        
        startNode = preorder[preStart]
        root = TreeNode(startNode) 

        index = hashmap[startNode] 

        start_len = index - inStart  

        root.left = self.binaryTree(preorder ,preStart+1, preStart + start_len, inorder, inStart, index-1, hashmap)

        root.right = self.binaryTree(preorder ,preStart+ start_len +1, preEnd, inorder,index+1 , inEnd, hashmap) 

        return root
