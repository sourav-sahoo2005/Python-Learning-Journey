# Find Second Largest Number
List = [19, 87, 64, 63, 74, 242, 84, 84, 837, 867,993, 993]
List = list(set(List))
new_List = List.copy()
maxValIdx = new_List.index(max(new_List))
new_List.pop(maxValIdx)



print(max(new_List))


# User se 5 numbers input lekar ascending order mein arrange karo.
Number = []
for i in range(5) :
    Number.append(int(input("Enter a Number : ")))

Number.sort()
print(Number)

