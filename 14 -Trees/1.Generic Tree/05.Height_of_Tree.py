from commons import predefined_generic_tree_inputs, TreeNode

def height_of_tree(root):
    if root == None:
        return 0
    
    height = 1
    max_height = 0
    for eachchild in root.children:
        max_height = max(max_height, height_of_tree(eachchild))
    
    height += max_height
    return height

root = predefined_generic_tree_inputs()
print(height_of_tree(root))