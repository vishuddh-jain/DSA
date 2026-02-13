class BinaryTreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

from commonBT import BinaryTreeNode

def print_binary_tree_detailed(root):
    if root == None:
        return

    print(root.data, end = ": ")

    if root.left :
        print(f"L->{root.left.data}", end = ",")
    else:
        print("L-> None", end = ",")

    
    if root.right :
        print(f"R->{root.right.data}")
    else:
        print("R-> None")

    print_binary_tree_detailed(root.left)
    print_binary_tree_detailed(root.right)

# root = BinaryTreeNode(1)
# root.left = BinaryTreeNode(2)
# root.right = BinaryTreeNode(3)
# print_binary_tree_detailed(root)