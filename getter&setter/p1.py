import threading
import datetime
import grade
import time
class Student:
    def __init__(self, roll_no, name, marks, admission_date):
        self.roll_no=roll_no
        self.name=name
        self._marks=marks
        self.admission_date = admission_date

    def set_marks(self):
        return self.__marks

    def get_marks(self, marks):
        if marks<0 and marks>100:
            raise ValueError("Invalid marks")
        self.__marks=marks

    def calculate_grade(self):
        return grade.calculate_grade(self.__marks)
    def display(self):
        print("Roll No:",self.roll_no)
        print("Name:",self.name)

def report_generation(self):
    print("Generating report")
    time.sleep(2)
    print("Report generated") 

try:
    roll_no=int(input("enter the roll no."))
    name=input("enter the name")
    marks=int(input("enter marks"))

    s=Student(roll_no, name, marks, datetime.date.today())
    

    report=threading.Thread(target=report_generation)
    report.start()
    report.join()
except ValueError as e:
    print(e)

