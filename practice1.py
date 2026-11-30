import grade
import datetime
import time
import threading

class invalidmarksError(Exception):
    pass
class student:
    def __init__(self,roll_no,name,course):
        self.roll_no=roll_no
        self.name=name
        self.course=course
        self.__marks=0       # here i have used private
        self.admission_date=datetime.date.today() # built in module of time giving todays date  
    
    
    def set_marks(self,marks):
        if 0<= marks<=100:
            self.__marks= marks
        else: 
            raise invalidmarksError("marks must be between 0 to 100")
        
    def get_marks(self):    
        return self.__marks
    
    def get_grade(self):
        return grade.get_marks(self.__marks)
    def __gt__(self,other):# itha bagh there are diff tyep of operratos we habe use greater than op,other is always taken as argument 
        return self.__marks>other.__marks
    
    def display(self):
        print("name:",self.name)
        print("roll_no:",self.roll_no)
        print("course:",self.course)
        print("admission date:",self.admission_date)# we have use and created it above 
        print("grade:",self.get_grade())# here we have creaded grade name python file and stored it in a get grade function
        
    def scolarshipstudent(student): 
        def __init__(self,name,roll_no,course,scolarship):
            super().__init__(name,roll_no,course)
            self.scolarship=scolarship
        def display(self):
            super().display()
            print("scolarship:",self.scolarship)       
    
class Classroom:
    def __init__(self,class_name):
        self.classname=class_name
        self.students=[]
    def add_students(self,student__obj):
        self.students.append(student__obj)    
        
        
