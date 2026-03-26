import csv

class Employee:
    def __init__(self, employee_id, name, department, designation, experience_years, basic_salary, bonus, deductions):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.designation = designation
        self.experience_years = int(experience_years)
        self.basic_salary = float(basic_salary)
        self.bonus = float(bonus)
        self.deductions = float(deductions)

    def net_salary(self):
        return self.basic_salary + self.bonus - self.deductions

    def annual_salary(self):
        return self.net_salary() * 12

    def salary_grade(self):
        salary = self.net_salary()
        if salary >= 65000:
            return "A"
        elif salary >= 50000:
            return "B"
        elif salary >= 40000:
            return "C"
        else:
            return "D"


class EmployeeAnalyzer:
    def __init__(self):
        self.employees = []

    def load_data_from_csv(self, filename):
        with open(filename, mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                employee = Employee(
                    row["employee_id"],
                    row["name"],
                    row["department"],
                    row["designation"],
                    row["experience_years"],
                    row["basic_salary"],
                    row["bonus"],
                    row["deductions"]
                )
                self.employees.append(employee)

    def show_all_employees(self):
        print("\nEmployee Salary Report")
        print("-" * 90)
        for employee in self.employees:
            print(
                f"ID: {employee.employee_id}, "
                f"Name: {employee.name}, "
                f"Dept: {employee.department}, "
                f"Designation: {employee.designation}, "
                f"Net Salary: {employee.net_salary():.2f}, "
                f"Annual Salary: {employee.annual_salary():.2f}, "
                f"Grade: {employee.salary_grade()}"
            )

    def highest_paid_employee(self):
        return max(self.employees, key=lambda employee: employee.net_salary())

    def lowest_paid_employee(self):
        return min(self.employees, key=lambda employee: employee.net_salary())

    def average_salary(self):
        total = sum(employee.net_salary() for employee in self.employees)
        return total / len(self.employees)

    def department_wise_average_salary(self):
        department_data = {}
        for employee in self.employees:
            if employee.department not in department_data:
                department_data[employee.department] = []
            department_data[employee.department].append(employee.net_salary())

        result = {}
        for department, salaries in department_data.items():
            result[department] = sum(salaries) / len(salaries)
        return result

    def experienced_employees(self, min_experience=5):
        return [employee for employee in self.employees if employee.experience_years >= min_experience]


# Main Program
analyzer = EmployeeAnalyzer()
analyzer.load_data_from_csv("employees.csv")
analyzer.show_all_employees()

highest = analyzer.highest_paid_employee()
print(f"\nHighest Paid Employee: {highest.name} - Net Salary: {highest.net_salary():.2f}")

lowest = analyzer.lowest_paid_employee()
print(f"Lowest Paid Employee: {lowest.name} - Net Salary: {lowest.net_salary():.2f}")

print(f"\nAverage Net Salary: {analyzer.average_salary():.2f}")

print("\nDepartment-wise Average Salary:")
for dept, avg_salary in analyzer.department_wise_average_salary().items():
    print(f"{dept}: {avg_salary:.2f}")

print("\nExperienced Employees (5+ years):")
for employee in analyzer.experienced_employees():
    print(f"{employee.name} - {employee.experience_years} years - Net Salary: {employee.net_salary():.2f}")
