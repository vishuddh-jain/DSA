class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class StackUsingLL:
    def __init__(self):
        self.head = None
        self.len = 0

    def push(self, data):
        newNode = Node(data)
        self.len+=1
        if self.head is None:
            self.head = newNode
            return f"Added {data} into the stack"
        newNode.next = self.head
        self.head = newNode
        return f"Added {data} into the stack"
    
    def top(self):
        if self.head is None or self.len == 0:
            return "Stack is empty , No top element present"
        return self.head.data
    
    def pop(self):
        if self.head is None or self.len == 0:
            return "Stack is empty , cannot POP element"
        dataAtTop = self.head.data
        self.head = self.head.next
        self.len -=1
        return dataAtTop

    def size(self):
        return self.len
    
    def is_empty(self):
        return self.len == 0
    
myStack = StackUsingLL()

print(myStack.is_empty())
print(myStack.push(10))
print(myStack.push(20))
print(myStack.push(30))
print(myStack.push(40))
print(myStack.is_empty())
print(myStack.pop())
print(myStack.pop())
print(myStack.size())
print(myStack.top())
