# Practical Assignment – Student Result Management System

# Requirements:
# 1. Take student name as input.
# 2. Take marks in 6 subjects.
# 3. Calculate percentage marks.
# 4. Calculate percentage.
# 5. Determine pass or fail (minimum 40 marks in every subject).
# 6. Assign a grade based on percentage.
# 7. Display a formatted result report.

print("Enter Student Detals one by one..")
Student_name = str(input("Name : "))

print("Enter marks in 6 subjects (out of 100) : ")
subject_mark = {
    "Physics" : int(input("Physics : ")),
    "Chemistry" : int(input("Chemistry : ")),
    "Mathematics" : int(input("Mathematics : ")),
    "Biology" : int(input("Biology : ")),
    "Odia" : int(input("Odia : ")),
    "English" : int(input("English : "))
}

# total mark and percentage
Total_mark = 0

for mark in subject_mark:
    Total_mark += subject_mark[mark]

print(f"Total mark is {Total_mark}")

percentage = (Total_mark/600)*100
print(f"Percentage : {percentage}%")


# pass fail
counter = 0
for mark in subject_mark:
    if subject_mark[mark] <= 40 :
        counter += 1

if counter == 0 :
    print("Student passed in all subject ..")
else:
    print(f"Student failed in {counter} subjects")

# Grade
if percentage >= 90 and percentage <= 100 :
    print("Grade : A+")
elif percentage >= 80 and percentage <= 89 :
    print("Grade : A")
elif percentage >= 70 and percentage <= 79 :
    print("Grade : B")
elif percentage >= 60 and percentage <= 69 :
    print("Grade : C")
elif percentage >= 40 and percentage <= 59 :
    print("Grade : D")
else :
    print("Grade : Fail")
        