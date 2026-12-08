class node:
    def __init__(self,name, price):
        self.name = name
        self.price = price
        self.left = None
        self.right = None
        
class linkelist:
    def __init__(self):
        self.head = None
        
    def  insert(self, name, price):
        newnode=node(name, price)
        if self.head is None:
            self.head=newnode   