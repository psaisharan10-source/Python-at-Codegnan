class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
        
        #inserting
    def insert_at_beg(self,data):
        newNode=Node(data)
        newNode.next=self.head
        self.head=newNode
    def insert_at_end(self,data):
        newNode=Node(data)
            #ll is empty
        if self.head is None:
            self.head=newNode
            return 
            ##LL is not empty
        current=self.head
        while current.next:
            current=current.next
        current.next=newNode
    def insert_at_middle(self,position,data):
        newNode=Node(data)
        if position==1:
            self.insert_at_beg(data)
            return
        curr=self.head
        for _ in range(position -2):
            curr=curr.next
        new_node_next=curr.next
        curr.next=newNode
    def delete_at_begining(self):
        if self.head is None:
            print("list is enmpty")
            return
        ##LL is not empty
        self.head=self.head.next
    def delete_at_end(self):
        if self.head is None:
            print("list is empty")
            return
        if self.head.next is None:
            self.head=None
            return
        curr=self.head
        while curr.next.next:
            curr=curr.next
                
            curr.next=None
            
    def delete_at_middle(self,pos):
        if self.head==None:
            print('List is empty')
        if pos==1:
            self.head=self.head.next
            ##ll has more than one element
        curr=self.head
        for _ in range(pos-2):
            curr=curr.next
        curr.next=curr.next.next
    def search(self,key):
        curr=self.head
        position=1
        while curr:
            if curr.data==key:
                print(f"{key} found at postion {position}")
                return 
            curr=curr.next
            position+=1
        print(f"{key} not found")
    def display(self):
        if self.head is None:
            print("List is empty")
            return
        curr=self.head
        while  curr:
            print(curr.data,end="->")
            curr=curr.next
        print("None")
ll=LinkedList()
ll.insert_at_beg(10)
ll.insert_at_beg(20)
ll.insert_at_end(40)
ll.insert_at_middle(3,30)
ll.display()
ll.delete_at_begining()
ll.delete_at_end()
ll.display()
ll.delete_at_middle(2)
ll.display()
ll.search(20)
ll.search(30)