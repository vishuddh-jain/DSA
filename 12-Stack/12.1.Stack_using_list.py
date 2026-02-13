class Stackusinglist:
    def __init__(self):
        self.__stack = []  # very important, changed self.stack to self.__stack to make the attribute "private" 
                           # via Python's name‑mangling so external code cannot accidentally access or overwrite 
                           # the internal list. 
    
    def push(self, data):
        self.__stack.append(data)
        print(f"Pushed {data} into stack")

    def size(self):
        return len(self.__stack)
    
    def is_empty(self):
        return len(self.__stack) == 0
    
    def top(self):
        if self.is_empty():
            print("Stack is empty, No top element")
            return None
        return self.__stack[-1] # or self.stack[len(self.stack) - 1]
    
    def pop(self):
        if self.is_empty():
            print("Stack is empty cannot pop element")
            return None
        return self.__stack.pop()
    
myStack = Stackusinglist()

print(myStack.is_empty())
print(myStack.push(1))
print(myStack.push(2))
print(myStack.push(3))
print(myStack.push(4))
print(myStack.is_empty())
print(myStack.pop())
print(myStack.pop())
print(myStack.size())
print(myStack.top())

# myStack.stack.# Now even after making our own class this line help to fetch all the other operations available for inbuilt stack
                # therefore to prevent this we are going to make our stack private
                # in line 3 we will make stack as private as it's attribute is same as inbuilt  

