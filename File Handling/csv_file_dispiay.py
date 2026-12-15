import csv
file = open("student.csv", "r")
reader = csv.reader(file)
print("Student Details")
print("---------------------------")
for row in reader:
    print(" | ".join(row))
file.close()