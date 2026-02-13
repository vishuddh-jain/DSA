class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        
class QueueUsingLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.len = 0

    def size(self):
        return self.len
    
    def is_empty(self):
        if self.size() == 0:
            return True
        return False
    
    def enqueue(self, data):
        newNode = Node(data)
        self.len +=1
        if self.head is None:
            self.head =newNode
            self.tail =newNode
        else:
            self.tail.next = newNode
            self.tail =newNode
        return f"Added {data} to the queue"
    
    def front(self):
        if self.is_empty():
            print("Queue is empty, no front present")

        return self.head.data
    
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty, no front present")
            return
        self.len -=1
        datatobereturned = self.head.data
        self.head = self.head.next
        if self.head == None:
            self.tail = None
        return datatobereturned
    
Q = QueueUsingLL()

print(Q.is_empty())
print(Q.enqueue(10))
print(Q.enqueue(20))
print(Q.enqueue(30))
print(Q.enqueue(40))
print(Q.is_empty())
print(Q.dequeue())
print(Q.dequeue())
print(Q.size())
print(Q.front())

