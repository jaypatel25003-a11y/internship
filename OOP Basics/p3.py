class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_average(self):
        average = sum(self.marks) / len(self.marks)
        return average

    def display_info(self):
        print("Student Name:", self.name)
        print("Marks:", self.marks)
        print("Average Marks:", self.calculate_average())

student1 = Student("Jay", [85, 90, 88, 95, 75])
student1.display_info()