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

def checkBSTOptimized(root):
    if root is None:
        return float("inf"), float("-inf"), True
    
    left_mini, left_maxi, left_isbst = checkBSTOptimized(root.left)
    right_mini, right_maxi, right_isbst = checkBSTOptimized(root.right)
    
    ans = (root.data > left_maxi and root.data < right_mini) and left_isbst and right_isbst
    
    return min(left_mini, root.data), max(right_maxi, root.data), ans 

print(checkBSTOptimized(root))