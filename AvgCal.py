Subject_Mark = {
    "Maths":90,
    "Biology":85,
    "Physics":82,
    "Chemistry":64,
    "Odia":88,
    "English":72
}
sum = 0 
for subjectmark in Subject_Mark:
    sum = sum + Subject_Mark[subjectmark]

avg = sum / len(Subject_Mark)

print("Average of the marks is :", avg)
    