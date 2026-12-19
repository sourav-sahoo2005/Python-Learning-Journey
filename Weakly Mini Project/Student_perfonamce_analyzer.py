"""
Weak - 1
Practical Assignment - Student Performance Analyzer 
(Weekly Mini Project) 

"""

""" Project requirements: """
# 1. Accept student name.
# 2. Accept marks in five subjects.
# 3. Calculate total and percentage.
# 4. Calculate grade.
# 5. Check pass or fail.
# 6. Display subject-wise performance.
# 7. Calculate average marks.
# 8. Display a formatted report.
# 9. Allow the user to analyze another student using a loop.

""" Bonus challenges: """
# - Reject marks outside 0–100.
# - Display the highest and lowest subject marks.
# - Display the number of subjects passed.
# - Handle invalid numerical input.

decission = True

while decission:
    student_name = str(input("Enter Student full name : "))

    subject_mark = {
        "Physics" : None,
        "Chemistry" : None,
        "Mathematics" : None,
        "Biology" : None,
        "Odia" : None,
        "English" : None
    }

    total = 0
    Grade = None
    status = None



    print("Enter each subject mark within 0-100 ")
    for sub in subject_mark :
        val = int(input(f"{sub} : "))
        if val >=0 and val <=100 :
            subject_mark[sub] = val
            total = total + val

        else :
            print("Invalid Input ! ") 
            break

    percentage = (total / (len(subject_mark)*100)) * 100


    #Grading

    if percentage >= 90 :
        Grade = "A+"
        status = "Pass"
    elif percentage >= 80 and percentage < 90 :
        Grade = "A"
        status = "Pass"
    elif percentage >= 70 and percentage < 80 :
        Grade = "B+"
        status = "Pass"
    elif percentage >= 60 and percentage < 50 :
        Grade = "B"
        status = "Pass"
    elif percentage >= 50 and percentage < 40 :
        Grade = "C"
        status = "Pass"
    elif percentage >= 30 and percentage < 40 :
        Grade = "D"
        status = "Pass"
    else :
        Grade = "F"
        status = "Fail"


    print(f"==================={student_name}=====================")
   
    for data in subject_mark :
        print(f"""   {data} :   {subject_mark[data]} | 100""")
    print(f""" Total Mark : {total} """)
    print(f""" Percentage : {percentage}% | Grade : {Grade} | Status : {status}
    """)

    decission = True if str(input("Do you want to Analyze Another Student type (Y/N) : ")).lower() == "y" else False
