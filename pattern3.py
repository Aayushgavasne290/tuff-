# def printrevpattern(n):
#     for i in range(n,0,-1):#outer loop for rows
#         for j in range(i):#inner loop for columns
#             print("*", end=" ")
#         print()
# printrevpattern(5)


class queue:
    def __init__(self):
        self.customers=[]
    def enquee(self,name):
        self.customers.append(name)
        print("customers name",name)
        
    def dequeue(self):
        if len(self.customers)==0:
            print("queis is empty")
        else:
            removed=self.customers.pop(0)
            print("cutomer is removed ",removed)
    def search(self,name):
        if name in self.customers:
            print("cutoemer name ",name)
        else:
            print("cutomer not found")
    def diplayall(self):
        print("all the custoemrs ",self.customers)
    def peek(self):
        if len(self.customers)==0:
            print("cusstomer is empoyt ")
        else:
            print("next cutomer",self.customers[0])     
bank=queue()

bank.enquee("amit")
bank.enquee("amot")  
bank.diplayall()

bank.peek()
bank.search("amor")
bank.dequeue()
bank.diplayall()                                          
                                            
                                            
                                           