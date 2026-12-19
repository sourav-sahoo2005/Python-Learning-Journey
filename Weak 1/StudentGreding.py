mark = int(input("Enter your marks between 0 to 100 : "))

# - 90–100: A+
# - 80–89: A
# - 70–79: B
# - 60–69: C
# - 40–59: D
# - Below 40: Fail

if mark >= 90 and mark <= 100 :
    print("Grade : A+")
elif mark >= 80 and mark <= 89 :
    print("Grade : A")
elif mark >= 70 and mark <= 79 :
    print("Grade : B")
elif mark >= 60 and mark <= 69 :
    print("Grade : C")
elif mark >= 40 and mark <= 59 :
    print("Grade : D")
else :
    print("Grade : Fail")