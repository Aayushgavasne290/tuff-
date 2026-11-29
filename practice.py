import grade
import datetime
class student:
    def __init__(self,roll_no,name,course):
        self.roll_no=roll_no
        self.name=name
        self.course=course
        self.__marks=0    
        self.admission_date=datetime.date.today()
        
    def set_marks(self,marks):
        if 0<=marks<=100:
            self.__marks=marks
        else:
            print("marks should be between 0 to 100")    

    def get_marks(self):
        return self.__marks

    def get_grade(self):
        return grade.get_marks(self.__marks)
    def display(self):
        print("roll no:",self.roll_no)
        print("name:",self.name)
        print("course:",self.course)
        print("marks:",self.__marks)
        print("grade:",self.get_grade())
        print("date of admission :",self.admission_date)
        
class classroom:
    def __init__(self,class_name):
        self.class_name=class_name
        self.students=[]
    def add_students(self,stduents_obj):
        self.students.append(stduents_obj)   
        
    def show_all(self):
        for s in self.students:
            s.display()     
                
        
s1=student(101,"sachin","B.Tech")
s2=student(102,"san","B.Tech")
s1.set_marks(90)
print("value fetched through get and set method:",s1.get_marks())
s2.set_marks(160)
print("value fetched through get and set method:",s2.get_marks())
# s1.display()          
# s2.display()     
c1=classroom("mca div a")
c1.add_students(s1)
c1.add_students(s2)
c1.show_all()