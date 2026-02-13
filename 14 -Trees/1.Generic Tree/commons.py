class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []
root = TreeNode(1)


def print_tree_detailed(root):
    if root == None:
        return
    
    print(f"{root.data}:",  end = "")

    for eachchild in root.children:
        print(eachchild.data, end = ',')
    print() 

    for eachchild in root.children:
        print_tree_detailed(eachchild)


def print_tree(root):
    print(root.data)
    for eachchild in root.children:
        print_tree(eachchild) # I can't just write 'print(eachchild)' as it contains the address not the data of the node


from commons import TreeNode, print_tree_detailed
def take_input():
    data = int(input("Enter the data for the node : "))
    node = TreeNode(data)
    num_children = int(input(f"Enter the no. of children for node {data}: "))

    for _ in range(num_children):
        child = take_input()
        node.children.append(child)
    return node


from commons import TreeNode, print_tree_detailed
from collections import deque
def take_input_level_wise():
    data = int(input("Enter data for the root : "))
    root = TreeNode(data)
    queue = deque([root])

    while queue:
        current_node = queue.popleft()
        num_children = int(input("Enter the no of children for" + str(current_node.data)))
        for i in range(num_children):
            child_data = int(input(f"Enter the data for child {i+1} of node {current_node.data}"))
            child_node = TreeNode(child_data)
            current_node.children.append(child_node)
            queue.append(child_node)
    return root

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


