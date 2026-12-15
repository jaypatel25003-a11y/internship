#Function to find area of rectangle.
def area_of_rectangle(length,width):
    return length*width

length=int(input("Enter the length:"))
width=int(input("Enter the width:"))
area=area_of_rectangle(length,width)
print("Area of rectangle:",area)