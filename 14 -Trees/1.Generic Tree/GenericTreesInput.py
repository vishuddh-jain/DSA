class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []

def predefined_generic_tree_inputs():
    # Tree
    root = TreeNode(1)
    child1 = TreeNode(2)
    child2 = TreeNode(3)
    child3 = TreeNode(4)
    child21 = TreeNode(5)
    root.children.append(child1)
    root.children.append(child2)
    root.children.append(child3)
    child2.children.append(child21)
    child21.children.append(TreeNode(6))
    child21.children.append(TreeNode(7))

    # Tree 1
    root1 = TreeNode(1)
    child1 = TreeNode(2)
    child2 = TreeNode(3)
    root1.children.append(child1)
    root1.children.append(child2)

    # Tree 2
    root2 = TreeNode(10)
    child21 = TreeNode(20)
    child22 = TreeNode(30)
    child23 = TreeNode(40)
    root2.children.append(child21)
    root2.children.append(child22)
    root2.children.append(child23)
    child22.children.append(TreeNode(50))

    # Tree 3
    root3 = TreeNode(100)
    child31 = TreeNode(200)
    child32 = TreeNode(300)
    root3.children.append(child31)
    root3.children.append(child32)
    child31.children.append(TreeNode(400))
    child32.children.append(TreeNode(500))
    child32.children.append(TreeNode(600))
    
    return root
