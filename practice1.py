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
                    
        
        
    def display()    