class Employee:
    def __init__(self, name, employee_id, basic_salary):
        self.name = name
        self.employee_id = employee_id
        self.basic_salary = basic_salary

    def calculate_salary(self):
        hra = self.basic_salary * 0.20
        da = self.basic_salary * 0.10
        total_salary = self.basic_salary + hra + da
        return hra, da, total_salary

    def display_salary(self):
        hra, da, total_salary = self.calculate_salary()

        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Basic Salary: ₹", self.basic_salary)
        print("HRA: ₹", hra)
        print("DA: ₹", da)
        print("Total Salary: ₹", total_salary)

emp1 = Employee("Krishna", 101, 30000)
emp1.display_salary()