# Printing elements within a range, like [20, 45]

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

def PrintElementsinRange(root, low, high):
    if root is None:
        return
    
    if low < root.data:
        PrintElementsinRange(root.left,low,high)
    
    if low <= root.data <= high:
        print(root.data, end = " ")
        
    if high > root.data:
        PrintElementsinRange(root.right, low, high)
        
print(PrintElementsinRange(root, low=10, high=30))