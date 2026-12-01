class stack:
    def __init__(self):
        self.stack = []
        self.cancelled=None
        
    def push(self,ticket_id):
        self.stack.append(ticket_id)# itha list ahe so apan list madhe append karat ahe 
        print("ticket booked", ticket_id)   
        
    def diplay(self):
        if len(self.stack)==0:# itha bag varcha push vala self.stacck ghetkla ahe 
            print("no tickets booked")
        else:
            print("booked  tickets:",self.stack)    
    def pop(self):
        if len(self.stack)==0:
            print("no booked tickets")
        else:
            self.cancelled=self.stack.pop()# itha list ahe so apan list madhe pop karat ahe 
            print("ticket cancelled",self.cancelled)     
    def cancelled_ticket(self):
        print("cancelled ticket:",self.cancelled)
        
    def search(self,ticket_id):
        if ticket_id in self.stack:
            print("ticket found")
        else:
            print("ticket not found")  
    def count(self):
        return len(self.stack)        
                  
s=stack()        
s.push(101)
s.push(102)   
s.diplay()
s.pop()      
s.cancelled_ticket()
s.search(101)
print("total tickets booked:", s.count())