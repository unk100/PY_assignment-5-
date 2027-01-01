class Employee:
    def __init__(self, emp_id, emp_name, emp_department, salary, working_days, leave_days):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.emp_department = emp_department
        self.salary = salary
        self.working_days = working_days
        self.leave_days = leave_days
        self.tot_sal = 0

    def calculate(self):
        self.dail_sal = self.salary / 30
        self.leaveday_sal = self.dail_sal * self.leave_days
        self.tot_sal = self.salary - self.leaveday_sal

    def displayinfo(self):
        print("\nEmployee ID:", self.emp_id, "\nEmployee name:", self.emp_name, "\nEmployee Department:", self.emp_department, "\nEmployee salary:", self.salary, "\nWorking days:", self.working_days, "\nLeave days:", self.leave_days, f"\nTotal salary: {self.tot_sal}")

emp1 = Employee("emp001", "Alex", "IT", 50000, 25, 5)
emp2 = Employee("emp002", "Bantu", "HR", 60000, 28, 2)
emp3 = Employee("emp003", "Chotu", "Finance", 55000, 27, 3)

employees = [emp1, emp2, emp3]

for emp in employees:
    emp.calculate()
    emp.displayinfo()

highest_paid = max(employees, key=lambda emp: emp.tot_sal)

print("\nHighest Paid Employee:")
highest_paid.displayinfo()
