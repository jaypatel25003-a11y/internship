age=int(input("Enter the age:"))
marks=int(input("Enter the marks:"))

if(age>=18 and marks>=40):
    print("You are eligible for exam")
elif(age>=18 or marks>=40):
    print("You meet one of the crteria of the exam")
else:
    print("You are not eligible for exam")