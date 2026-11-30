
import grade
import datetime
import time
import threading
import asyncio

class invalidmarksError(Exception):
    pass


class student:
    def __init__(self, roll_no, name, course):
        self.roll_no = roll_no
        self.name = name
        self.course = course
        self.__marks = 0
        self.admission_date = datetime.date.today()

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            raise invalidmarksError("marks must be between 0 to 100")

    def get_marks(self):
        return self.__marks

    def get_grade(self):
        return grade.get_marks(self.__marks)

    def __gt__(self, other):
        return self.__marks > other.__marks

    def display(self):
        print("name:", self.name)
        print("roll_no:", self.roll_no)
        print("course:", self.course)
        print("admission date:", self.admission_date)
        print("grade:", self.get_grade())


class ScholarStudent(student):
    def __init__(self, roll_no, name, course, scholarship):
        super().__init__(roll_no, name, course)
        self.scholarship = scholarship

    def display(self):
        super().display()
        print("scholarship:", self.scholarship)


class Classroom:
    def __init__(self, class_name):
        self.classname = class_name
        self.students = []

    def add_students(self, student_obj):
        self.students.append(student_obj)

    def showall(self):
        for s in self.students:
            s.display()

    def generate_report(self, classroom_obj):
        print("generating the report")
        time.sleep(2)
        classroom_obj.showall()
        print("report is generated")

    async def send_notification(self, student_obj):
        print(f"sending result {student_obj.name}")
        await asyncio.sleep(2)
        print("notification sent")


# Taking input from user

roll1 = int(input("Enter roll number of student 1: "))
name1 = input("Enter name of student 1: ")
course1 = input("Enter course of student 1: ")

roll2 = int(input("Enter roll number of student 2: "))
name2 = input("Enter name of student 2: ")
course2 = input("Enter course of student 2: ")

roll3 = int(input("Enter roll number of scholar student: "))
name3 = input("Enter name of scholar student: ")
course3 = input("Enter course of scholar student: ")
scholarship = int(input("Enter scholarship amount: "))


s1 = student(roll1, name1, course1)
s2 = student(roll2, name2, course2)
s3 = ScholarStudent(roll3, name3, course3, scholarship)


# Taking marks from user

marks1 = int(input("Enter marks of student 1: "))
marks2 = int(input("Enter marks of student 2: "))
marks3 = int(input("Enter marks of student 3: "))

s1.set_marks(marks1)
s2.set_marks(marks2)
s3.set_marks(marks3)


# Creating classroom

class_name = input("Enter classroom name: ")

c1 = Classroom(class_name)

c1.add_students(s1)
c1.add_students(s2)
c1.add_students(s3)

c1.showall()


# Creating thread for report

t1 = threading.Thread(target=c1.generate_report, args=(c1,))
t1.start()
t1.join()
