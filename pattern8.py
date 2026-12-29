# n = 5

# for row in range(n):
#     for col in range(n):
#         if row == 0 or row == n - 1 or col == 0 or col == n - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

## priority queue 
class peiprityqueue:
    def __init__(self):
        self.patients=[]
        
    def add_pateint(self,name,id,priority):
        pateint=(id,name,priority)
        self.patients.append(pateint)
        
        self.patients.sort(key=lambda x:x[2])
        print("patient added ",name)
        
    def display_next(self):
        if len(self.patients)==0:
            print("quueue is empty")
        else:
            print("next patient is ",self.patients[0])
    def dequeue(self):
        if len(self.patients)==0:
            print("quqeue is empty")
        else:
            treaated=self.patients.pop(0)
            print("patient treated",treaated)                        
    def displayall(self):
        if len(self.patients)==0:
            print("no patients ")
        else:
            for patient in self.patients:
                print(patient)            
hospital=peiprityqueue()
hospital.add_pateint(101,'amit',3)
hospital.add_pateint(102,'om',4)
print("Waiting Patients:")
hospital.display_all()

# Display next patient
hospital.display_next()

# Treat and remove patient
hospital.dequeue()

# Display remaining patients
print("Remaining Patients:")
hospital.display_all()
