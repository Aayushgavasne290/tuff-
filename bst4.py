class priority_queue:
    def __init__(self):
        self.queue = []
    def enqueue(self,pid,name,priority):
        # patient = (pid,name,priority)
        self.queue.append((name,pid,priority))
        self.queue.sort(key=lambda x: x[2])  # sort by priority
        print("patient added")
        
    def display(self):
        if len(self.queue)==0:
            print("no patients in queue")
        else:
            print("patients in queue is:",self.queue[0])
    def dequeue(self):
        if len(self.queue)==0:
            print("no patients in queue")
        else:
            patient=self.queue.pop(0)
            print("patient treated:",patient)
    def displayall(self):
        if len(self.queue)==0:
            print("no patients in queue")
        else:
            print("patients in queue:",self.queue)                
                
p=priority_queue()
p.enqueue(101,"ram",1)   
p.enqueue(102,"sham",2)
p.enqueue(103,"ravi",3)
p.display()
# 
p.dequeue()
p.displayall()