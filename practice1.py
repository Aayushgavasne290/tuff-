# import grade
# import datetime
# import time
# import threading

# class invalidmarksError(Exception):
#     pass
# class student:
#     def __init__(self,roll_no,name,course):
#         self.roll_no=roll_no
#         self.name=name
#         self.course=course
#         self.__marks=0       # here i have used private
#         self.admission_date=datetime.date.today() # built in module of time giving todays date  
    
    
#     def set_marks(self,marks):
#         if 0<= marks<=100:
#             self.__marks= marks
#         else: 
#             raise invalidmarksError("marks must be between 0 to 100")
        
#     def get_marks(self):    
#         return self.__marks
    
#     def get_grade(self):
#         return grade.get_marks(self.__marks)
#     def __gt__(self,other):# itha bagh there are diff tyep of operratos we habe use greater than op,other is always taken as argument 
#         return self.__marks>other.__marks
    
#     def display(self):
#         print("name:",self.name)
#         print("roll_no:",self.roll_no)
#         print("course:",self.course)
#         print("admission date:",self.admission_date)# we have use and created it above 
#         print("grade:",self.get_grade())# here we have creaded grade name python file and stored it in a get grade function
        
#     def scolarshipstudent(student): 
#         def __init__(self,name,roll_no,course,scolarship):
#             super().__init__(name,roll_no,course)
#             self.scolarship=scolarship
#         def display(self):
#             super().display()
#             print("scolarship:",self.scolarship)       
    
    
# class Classroom:
#     def __init__(self,class_name):
#         self.classname=class_name
#         self.students=[]# itha apan list ghetli tya mule append karnar kahli okay edx self.students.append ketword ani mag tyacha object from pass arguemnets
#     def add_students(self,student__obj):
#         self.students.append(student__obj)    
        
#     def showall(self):
#         for s in self.students:
#             s.display()    
#     def generate_report(self,classroom_obj):
#             print("genarating thr report")
#             time.sleep(2)
#             classroom_obj.showall()
#             print("report is genrated") 
            
#     async def send_notifiaction(student__obj):
#         print(f"sending result{student__obj}")
#         await asyncio.sleep(2)
#         print("notifiaction send")        
        
# s1 = student(101, "sachin", "B.Tech")
# s2 = student(102, "san", "B.Tech")
# s3 = ScholarStudent(103, "aarav", "mca", 25000)

# s1.set_marks(90)
# s2.set_marks(160)
# s3.set_marks(96)

# c1 = classroom("mca div a")
# c1.add_students(s1)
# c1.add_students(s2)
# c1.add_students(s3)  
# c1.show_all()       
# t1 = threading.Thread(target=generate_report, args=(c1,))
# t1.start()
# t1.join()

import time
import grade
import datetime
import asyncio
import random
import threading


class  insufficientbalanceError(Exception):  # ha custom exception ahe 
    pass
class Account:
    def __init__(self,holder):
        self.account_no=random.randint(0000,9999)
        self.holder=holder
        self.opened_date=datetime.date.today()
        self.__balance=0
    def deposit(self,amount):
        if amount >0:
            self.__balance+=amount
        else:    
            raise ValueError("deposit amount must be greater than 0!")
    def withdraw(self,amount):
        if amount <= self.__balance:
            self.__balance-= amount
        else:
            raise insufficientbalanceError("insufficent balance for withdrawdl.")   
             
    def get_balance(self):
        return self.__balance
    def calulate_interst(self):
        return grade.get_intreset(self.__balance)         
    
    def __gt__(self, other):
        return self.__balance > other.__balance
    
    def display(self):
        print("account NO:",self.account_no)
        print("Holder Name:", self.holder_name)
        print("Balance:", self.__balance)
        print("Yearly Interest:", self.calculate_interest())
        print("Opened Date:", self.opened_date)
        
    def savings_account(Account):
        def __init__(self,holder_name,min_balance):
            super().__init__(holder_name)
            self.min_balance=min_balance
            
        def display(self):
            super().display()
            print("minimum balance req",self.min_balance)    
            
            
            
class bank:
    def __init__(self, bank_time):
        self.bank_name=self.bank_name
        self.accounts=[]                    
    def add_account(self,acc_obj):
        self.accounts.append(acc_obj)
    def show_all(self):
        for aac in self.accounts:
            aac.display()
            
    def genarate_report():
        print("started")
        time.sleep(3)
        print("report complete ")
    def send_notif():
        print 
                   