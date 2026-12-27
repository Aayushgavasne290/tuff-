class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
class linkedlist:
    def __init__(self):
        self.head=None        
        
    def insert(self,data):
        new=node(data)## new mmadhe data ahe bagh ithha  
        
        if self.head is None:
            self.head=new
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new        
            
    
    def display(self):
        temp=self.head
        
        while temp is not None:
            print(temp.data,end=" ")
            temp=temp.next
        print("None")    
        
    def search(self,key):
        temp=self.head
        while temp is not None:
            if temp==key:
                print("elemt found")
                return
            temp=temp.next
    def delete(self,key):
        temp=self.head
        prev=None
        while temp is not None:
            if temp.data==key:
                if prev is None:
                    self.head=temp.next
                else:
                    prev.next=temp.next
                print("element deleted")
                return
            prev=temp
            temp=temp.next
li=linkedlist()
li.insert(10)
li.insert(20)       

li.display ()

li.search(20)

li.delete(10)
li.display()              
                             

