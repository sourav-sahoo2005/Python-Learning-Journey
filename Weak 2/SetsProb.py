"""
Intermediate
6. Do sets ka union aur intersection find karo.
7. Do sets ka symmetric difference find karo.
8. Check karo ki ek set dusre ka subset hai ya nahi.
9. User se 10 numbers input lekar duplicates remove karo.
10. Tuple unpacking se student details print karo.

"""
A = { 10, 59, 25, 78, 69}
B = { 30, 10, 45, 25, 90}

Union = A.union(B)
print(f"Union : {Union}")

InterSection = A.intersection(B)
print(f"Intersection : {InterSection}")

Symmetri_Difference = A.symmetric_difference(B)
print(f"Symmetric Difference : {Symmetri_Difference}")

Subset = A.issubset(B)
print("A subset of B : ", Subset)

Subset = B.issubset(A)
print("B subset of A : ", Subset)

X = set()
# print(X)
for i in range(0, 10) :
    val = int(input("Enter a number : "))
    X.add(val) 

    # Set autometically remove the Duplicate

print(X)

Student_Details = ("Sourav Sahoo", 21, "MCA", "Python Dveloper")
# unpack the tuple
name , age, education, domain = Student_Details
print(f"Name : {name} \n Age : {age} \n Education : {education} \n Domain : {domain}")

