# Even aur odd numbers ko separate lists mein store karo.
List = [19, 87, 64, 63, 74, 242, 84, 84, 837, 867, 993]
Odd_List = []
Even_List = []

for item in List :
    if item % 2 == 0 :
        Even_List.append(item)
    else :
        Odd_List.append(item)

print(f"Even List : {Even_List}")
print(f"Odd List : {Odd_List}")

