class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

def print_ll(head):
    temp = head
    while (temp != None):
        print(temp.data, end  = "->")
        temp = temp.next
    print(None)

def create_LL_from_list(l1):
    head = None
    tail = None
    for value in l1:
        newNode = Node(value)
        if head == None:
            head = newNode
            tail = newNode
        else:
            tail.next = newNode
            tail = newNode
    return head

def get_middle(head):
    if head is None:
        return head
    slow = head
    fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    return slow

def take_input_better():
    value = int(input("Enter the value of node : "))
    head = None
    tail = None

    while(value != -1):
        newNode = Node(value)
        if head == None:
            head = newNode
            tail = newNode
        else:
            tail.next = newNode
            tail = newNode
            
        value = int(input("Enter the value of node : "))

    return head

def length_of_ll(head):
    temp = head
    count = 0
    while (temp != None):
        temp = temp.next
        count+=1
    return count

def insert_at_head(head, data):
    newNode = Node(data)
    newNode.next = head
    head = newNode
    return head
     
def sort_ll(head):
    if head is None or head.next is None:
        return head

    temp = head
    while temp.next != None:
        if temp.data > temp.next.data:
            temp.data, temp.next.data = temp.next.data, temp.data
        temp = temp.next
    return head

def merge_two_sorted_ll(head1, head2):
    if head1 is None:
        return head2
    if head2 is None:
        return head1
    
    finalhead = None
    finaltail = None

    while head1 is not None and head2 is not None:
        if head1.data < head2.data:
            if finalhead is None:
                finalhead=head1
                finaltail=head1
            else:
                finaltail.next = head1
                finaltail = head1
            head1 = head1.next
        else:
            if finalhead is None:
                finalhead=head2
                finaltail=head2
            else:
                finaltail.next = head2
                finaltail = head2
            head2 = head2.next

    if head1 is not None:
        finaltail.next = head1
    if head2 is not None:
        finaltail.next = head2
    return finalhead
