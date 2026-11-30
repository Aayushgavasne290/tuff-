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

#  inheritance 
class ScholarStudent(student):
    def __init__(self, roll_no, name, course, scholarship):
        super().__init__(roll_no, name, course)
        self.scholarship = scholarship

    def display(self):
        super().display()
        print("scholarship:", self.scholarship)


s1 = student(101, "sachin", "B.Tech")
s2 = student(102, "san", "B.Tech")
s3 = ScholarStudent(103, "aarav", "mca", 25000)

s1.set_marks(90)
s2.set_marks(160)
s3.set_marks(96)

c1 = classroom("mca div a")
c1.add_students(s1)
c1.add_students(s2)
c1.add_students(s3)  
c1.show_all()       

        #  remaing two question and and scenearios will do tommrow 