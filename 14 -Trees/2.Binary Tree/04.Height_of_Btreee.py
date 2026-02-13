from commonBT import BinaryTreeNode

def height(root):
    if root is None:
        return 0
    
    left_height = height(root.left)
    right_height = height(root.right)

    height_of_tree = 1 + max(left_height, right_height)

    return height_of_tree

# root = BinaryTreeNode(1)
# root.left = BinaryTreeNode(2)
# root.right = BinaryTreeNode(3)
root = BinaryTreeNode(40)
root.left = BinaryTreeNode(11)
root.right= BinaryTreeNode(94)
root.left.left = BinaryTreeNode(5)
root.left.right = BinaryTreeNode(24)
root.right.left = BinaryTreeNode(52)
print(height(root))
