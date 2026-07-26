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

def checkBST(root):
    if root is None:
        return True
    
    left_max = find_max(root.left)
    right_min = find_min(root.right)
    
    left_BST = checkBST(root.left)
    right_BST = checkBST(root.right)
    
    ans = left_BST and right_BST and (left_max < root.data) and (root.data < right_min)
    
    return ans

def find_max(node):
    if node is None:
        return float("-inf")
    
    left_max = find_max(node.left)
    right_max = find_max(node.right)
    
    ans = max(left_max, right_max, node.data)
    return ans 
    

def find_min(node):
    if node is None:
        return float("inf")
    
    left_min = find_min(node.left)
    right_min = find_min(node.right)
    
    ans = min(left_min,right_min, node.data)
    return ans

print(checkBST(root))

    