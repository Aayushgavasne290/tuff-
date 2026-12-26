# def print_pattern(n):
#     for i in range(n): #first here we have outer loop where * will be print
#         for j in range(i+1):#here j check the column for the space , and i+1 will increment till n
#             print("*",end=" ")

#         print()
# print_pattern(5)          

class stack:
    def __init__(self):
        self.history=[]
        
    def push(self,url):
        self.history.append(url)
        print("website added",url)
    def pop(self):
        if len(self.history==0):
            print("history is none")
        else:
            removed=self.history.pop()
            print("backed to the prervios page")
            print("removed websiter:",removed)    
    def display(self):
        print("browzer history",self.history)
    def search(self,url):
        if url in self.history:
            print("webisyt foound",url)
        else:
            print("not found")
    def count(self):
        print("total webites",len(self.history))
        
                    
browzer=stack()
browzer.push("google com")
browzer.push("meta facebook")

browzer.display()

browzer.pop()
browzer.search("goggle com")
browzer.count()            