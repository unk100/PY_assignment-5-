class Student:
    def __init__(self, stud_id, stud_name, course, marks1, marks2, marks3, marks4, marks5):
        self.stud_id = stud_id
        self.stud_name = stud_name
        self.course = course
        self.marks1 = marks1
        self.marks2 = marks2
        self.marks3 = marks3
        self.marks4 = marks4
        self.marks5 = marks5

    def displayinfo(self):
        print("\nStudent Id:", self.stud_id, "\nStudent name:", self.stud_name, "\nCourse:", self.course, "\nMarks1:", self.marks1, "\nMarks2:", self.marks2, "\nMarks3:", self.marks3, "\nMarks4:", self.marks4, "\nMarks5:", self.marks5)

    def calculatepercent(self):
        self.percent = ((self.marks1 + self.marks2 + self.marks3 + self.marks4 + self.marks5) * 100)/500
        print(f"Percentage:{self.percent}%")

    def grade(self):
        if self.percent >= 90:
            print("Grade: A+")
        elif self.percent >= 80:
            print("Grade: A")
        elif self.percent >= 70:
            print("Grade: B")  
        elif self.percent >= 60:
            print("Grade: C")
        elif self.percent >= 50:
            print("Grade: D")
        elif self.percent >= 40:
            print("Grade: E")
        elif self.percent >= 35:
            print("Grade: F")
        else:
            print("Failed!")

stu1 = Student("stu001", "Alex", "TYCS", 80, 70, 60, 65, 84)
stu2 = Student("stu002", "Bantu", "TYIT", 88, 60, 66, 47, 76)
stu3 = Student("stu003", "Chotu", "BCOM", 34, 23, 19, 25, 35)
stu1.displayinfo()
stu1.calculatepercent()
stu1.grade()
stu2.displayinfo()
stu2.calculatepercent()
stu2.grade()
stu3.displayinfo()
stu3.calculatepercent()
stu3.grade()