"""
Project objective: Students ke technical skills ko compare karna.
Requirements
- Student A ke skills store karo.
- Student B ke skills store karo.
- Common skills find karo.
- Unique skills find karo.
- Student A ke exclusive skills find karo.
- Total unique skills calculate karo.

Extra challenge
- User se skills input lo.
- Automatically duplicate skills remove karo.
- Dono students ka skill comparison report generate karo.

"""


skill_a = input("Enter Student A all Skills separated by space : " ).lower()
skill_b = input("Enter Student B all Skills separated by space : " ).lower()

A_Skill = skill_a.split(" ")
B_Skill = skill_b.split(" ")

student_a = set(A_Skill)
student_b = set(B_Skill)

print(A_Skill,"\n",B_Skill)
print(student_b,"\n",student_a)


common_skills = student_a.intersection(student_b)
print(f"Common Skills : {common_skills}")

unique_skills = student_a.union(student_b)
print(f"Unique Skills : {unique_skills}")

exclusive_a = student_a.difference(student_b)
print(f"Student A Exclusive Skills : {exclusive_a}")

print("Total Unique Skills : ", len(unique_skills))

