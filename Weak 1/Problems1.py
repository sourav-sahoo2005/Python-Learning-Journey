# Check Even or Odd Number
number = int(input("Enter a Number: "))

if number % 2 == 0 :
    print("Even")
else:
    print("Odd")


# Largest of three number
a = int(input("Enter 1st Number : "))
b = int(input("Enter 2nd Number : "))
c = int(input("Enter 3rd Number : "))

if a >= b :
    if a >= c:
        print(a," is Greater")
    else:
        print(c," is Greater")
else:
    if b >= c :
        print(b," is Greater")
    else:
        print(c," is Greater")


# Check whether a student passed using marks >= 40 and attendance >= 75.

marks = int(input("Enter student Marks : "))
attendence = int(input("Enter Student Attendence : "))

if marks >= 40 and attendence >= 75 :
    print("Student Passed")
else:
    print("Student Failed ! ")


# Calculate the square and cube of a number.
number = int(input("Enter a number to calculate square and cube of a number : "))
print("Square :",number ** 2)
print("Cube :",number ** 3)