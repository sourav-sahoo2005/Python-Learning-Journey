# List are mutable but tuple are immutable
# list = [1,2,3,4,5]  tuple = (1,2,3,4,5)

#Write a programme to collect 7 fruit names in a list

count = 0
frouts = []

while count < 7 :
    frout = str(input("Enter a Frout Name : "))
    frouts.append(frout)
    count = count + 1

print(frouts)



# Writea programme to accept the mark of 6 students and display the mark in sorted manner.

count = 0
marks = []
sum = 0

while count < 6 :
    mark = int(input(f"Enter the mark of student {count + 1} : "))
    sum = sum + mark
    marks.append(mark)
    count = count+1

marks.sort()

print("The mark of 6 student in sorted manner is : ",marks)
print(f"The average of mark is : {sum/(count + 1)} ")



# write a programme to count the number of even and odd numbers in a list of 10 numbers.

numbers = [42, 17, 89, 5, 63, 28, 91, 14, 76, 33]

count_even = 0 

for num in numbers :
    if num % 2 == 0:
        count_even += 1

print(f"Total number of even number is : {count_even}")





