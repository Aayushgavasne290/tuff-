# linked list implementation
class node:
    def __init__(self,pid ,name ,quantity, price):
        self.pid = pid
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None
        
# linked list class implementation just used another name for it to avoid confusion with the node class
class productlist:
    def __init__(self):
        self.head=None
        
    def add_product(self,pid, name, quantity, price):
        new_node=node(pid, name, quantity, price)
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node
        print("product added")    # hey loop fir vayasthai
            
            # search kela adhi pasun ghosit temp amdhe hoti so tylach firvala 
            # mag check kela ki temp madhe vlaue ahe ka nahi asel ani same id asel tar found  natr parat temp=temp.next=new_node
    def search_product(self, pid):
        temp=self.head
        while temp is not None:
            if temp.pid==pid:
                print("product found")
                return 
            temp=temp.next  
            
    def update_quqantity(self,pid,quantity):
        temp=self.head
        while temp is not None:
            if temp.pid==pid:
                temp.quantity=quantity
                print("quantity updated")
                return
            temp=temp.next     
                         
    def delete_product(self,pid):
        temp=self.head
        previous=None
        while temp is not None:
            if temp.pid==pid:
                if previous is None:
                    self.head=temp.next  
                else:
                    previous.next=temp.next   
                print("product deleted")
                return
            previous=temp
            temp=temp.next     
    def display_product(self):
        temp=self.head
        while temp is not None:
            print("Product ID:", temp.pid)
            print("Product Name:", temp.name)
            print("Product Quantity:", temp.quantity)
            print("Product Price:", temp.price)
            print("------------------------")
            temp=temp.next
            
    def high_priceproduct(self):
        if self.head is None:
            print("no products available ")
            return
        temp=self.head
        high=temp
        while temp is not None:
            if temp.price>high.price:
                high=temp
            temp=temp.next
        print("Highest price product:")
        print("Product ID:", high.pid)
        print("Product Name:", high.name)
        print("Product Price:", high.price)
l=productlist()
l.add_product(1,"product1",10,100)
l.add_product(2,"product2",5,200)
l.add_product(3,"product3",8,150)
l.display_product()
l.search_product(2)
l.high_priceproduct()
l.delete_product(1)                            