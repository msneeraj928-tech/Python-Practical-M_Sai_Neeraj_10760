# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 3 - Object-Oriented Programming in Python
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    """Base class for every employee type."""
    role = "Employee"

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"[{self.role}] ID: {self.emp_id} | Name: {self.name} | Dept: {self.department}")


class FullTimeEmployee(Employee):
    role = "Full-Time"
    HRA_RATE = 0.20  # House Rent Allowance: 20% of base
    DA_RATE = 0.10   # Dearness Allowance: 10% of base

    def __init__(self, emp_id, name, department, base_salary, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.HRA_RATE
        da = self.base_salary * self.DA_RATE
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        super().display_info()
        print(f"    Base: Rs. {self.base_salary:,.2f} | HRA {self.HRA_RATE:.0%} | DA {self.DA_RATE:.0%} | Bonus: Rs. {self.bonus:,.2f}")


class PartTimeEmployee(Employee):
    role = "Part-Time"

    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, base_salary=0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"    Rate: Rs. {self.hourly_rate:,.2f}/hr | Hours worked: {self.hours_worked}")


class Intern(Employee):
    role = "Intern"

    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        attendance_factor = self.attendance_pct / 100  # e.g. 90% attendance -> 0.90
        return self.base_salary * attendance_factor

    def display_info(self):
        super().display_info()
        print(f"    Fixed stipend: Rs. {self.base_salary:,.2f} | Attendance: {self.attendance_pct}%")


def generate_payroll(employees):
    print("=" * 74)
    print(f"{'MONTHLY PAYROLL REPORT':^74}")
    print("=" * 74)

    total = 0.0
    totals_by_role = {}
    for emp in employees:          # polymorphism: same calls, different behaviour
        emp.display_info()
        salary = emp.calculate_salary()
        print(f"    Net salary payable: Rs. {salary:,.2f}\n")
        total += salary
        totals_by_role[emp.role] = totals_by_role.get(emp.role, 0) + salary

    print("-" * 74)
    print(f"{'Summary':<30}{'Employees':>10}{'Amount (Rs.)':>20}")
    for role, amount in totals_by_role.items():
        count = sum(1 for e in employees if e.role == role)
        print(f"{role:<30}{count:>10}{amount:>20,.2f}")
    print("-" * 74)
    print(f"{'TOTAL EXPENDITURE':<40}{len(employees):>0} employees{total:>20,.2f}")
    print("=" * 74)


def main():
    employees = [
        FullTimeEmployee(1001, "Dr. Anita Rao", "Computer Science", 85000, bonus=10000),
        PartTimeEmployee(2001, "Vikram Joshi", "Mathematics", 800, 60),
        Intern(3001, "Ishita Gupta", "Library", 12000, 90),
        FullTimeEmployee(1002, "Prof. Sandeep Kulkarni", "Physics", 95000, bonus=15000),
        PartTimeEmployee(2002, "Neha Bansal", "English", 650, 45),
        Intern(3002, "Arjun Mehta", "Administration", 10000, 75),
        FullTimeEmployee(1003, "Rakesh Tiwari", "Accounts", 52000),
    ]
    generate_payroll(employees)


if __name__ == "__main__":
    main()
