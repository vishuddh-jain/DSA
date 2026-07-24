class BSTNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        
# Printing Inorder : Always sorted for a BST

def print_bst(root):
        if root is None:
            return 
        
        print_bst(root.left)
        print(root.data, end =" ")
        print_bst(root.right)
    

root = BSTNode(20)
root.left = BSTNode(10)
root.right = BSTNode(30)
root.left.left = BSTNode(5)
root.left.right = BSTNode(15)
root.right.left = BSTNode(25)
root.right.right = BSTNode(35)
print(print_bst(root))
        