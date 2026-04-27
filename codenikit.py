# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
node1 = Node('I Like Me Better by Lauv')
print(node1.data)
head = node1

def traverseLinkedList():
        current = head
        while(current):
            print(current.data, end=" -> ")
            current = current.next

def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode

def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        prev = None
        
        while(prev.data != node):
            prev = current
            current = current.next
            
            if(current == None):
                print('The node does not exist')
                return
            
    newNode.next = current
    prev.next = newNode
        
insertNodeAtTheBeginning('Double Take by Dhruv')
insertNodeAtTheEnd('Thick and Thin by Lany')

traverseLinkedList()
