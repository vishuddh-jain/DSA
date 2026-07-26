# Using th concept of limits you have to check whether the tree is BST or Not

class BSTNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        
root = BSTNode(20)
root.left = BSTNode(10)
root.right = BSTNode(30)
root.left.left = BSTNode(5)
root.left.right = BSTNode(15)
root.right.left = BSTNode(25)
root.right.right = BSTNode(35) 

def checkBST_limit(root, mini, maxi):
    if root is None:
        return True
    
    if root.data < mini and root.data> maxi:
        return False
    
    ansLeft = checkBST_limit(root.left, mini, root.data-1)
    ansRight = checkBST_limit(root.left, root.data+1, maxi)
    
    return ansLeft and ansRight

print(checkBST_limit(root, mini=float('-inf'), maxi= float('inf')))