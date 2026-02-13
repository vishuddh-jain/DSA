from commonBT import BinaryTreeNode

def check_balance(root):
    if root is None:
        return 0, True
    
    left_height, left_bal = check_balance(root.left)
    right_height, right_bal = check_balance(root.right)

    current_balanced = left_bal and right_bal and (left_height - right_height) <= 1
    current_height = 1 + max(left_height, right_height)

    return current_height, current_balanced
 
# root = BinaryTreeNode(40)
# root.left = BinaryTreeNode(11)
# root.right= BinaryTreeNode(94)
# root.left.left = BinaryTreeNode(5)
# root.left.right = BinaryTreeNode(24)
# root.right.left = BinaryTreeNode(52)

root = BinaryTreeNode(1)
root.left = BinaryTreeNode(2)
root.left.left = BinaryTreeNode(3)

print(check_balance(root))