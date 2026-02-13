from commons import predefined_generic_tree_inputs, TreeNode

# def predefined_generic_tree_inputs():
#     # Tree 3
#     root3 = TreeNode(100)
#     child31 = TreeNode(200)
#     child32 = TreeNode(300)
#     root3.children.append(child31)
#     root3.children.append(child32)
#     child31.children.append(TreeNode(400))
#     child32.children.append(TreeNode(500))
#     child32.children.append(TreeNode(600))
#     return root3

def count_nodes(root):
    if root == None:
        return 0
    
    NoOfNodes = 1

    for eachchild in root.children:
        NoOfNodes = NoOfNodes + count_nodes(eachchild)
                                                 
    return NoOfNodes

root3 = predefined_generic_tree_inputs()
print(count_nodes(root3))