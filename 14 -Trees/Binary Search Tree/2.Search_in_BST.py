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


# Searching in A BST

def SearchInBST(root, value):
    if root is None:
        return False
    
    if root.data == value:
        return True
    
    if root.data > value:
        return SearchInBST(root.left, value)
    
    if root.data < value:
        return SearchInBST(root.right, value)

print(SearchInBST(root, value = 25))