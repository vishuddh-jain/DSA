class QueueUsingList:
    def __init__(self):
        self.__queue = []

    def size(self):
        return len(self.__queue)
    
    def is_empty(self):
        if len(self.__queue) == 0:
            return True
        return False

    def enqueue(self, data):
        self.__queue.append(data)
        print(f"added {data} in the queue")

    def front(self):
        if self.size == 0:
            print("Queue is empty, can't find the front element")
            return None
        return self.__queue[0]
         
    
    def dequeue(self):
        if self.size == 0:
            print("Queue is empty, can't find the front element")
            return None
        return self.__queue.pop(0)
        
        
    
myQueue = QueueUsingList()


print(myQueue.is_empty())
print(myQueue.enqueue(1))
print(myQueue.enqueue(2))
print(myQueue.enqueue(3))
print(myQueue.enqueue(5))
print(myQueue.is_empty())
print(myQueue.dequeue())
print(myQueue.dequeue())
print(myQueue.size())
print(myQueue.front())