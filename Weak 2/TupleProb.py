"""
Beginner
Ek tuple mein 5 numbers store karo.
Tuple ka maximum aur minimum find karo.
Tuple ko reverse karo.
Tuple mein kisi number ki frequency find karo
List ko set mein convert karo.

"""

data = (91,3,5,7,10,3,5,5,8,2,4,6)

maxVal = max(data)
minVal = min(data)

reversed_data = list(data)
reversed_data.reverse()
reversed_data = tuple(reversed_data)
print("Reversed Tuple : ",reversed_data)

ferquency = data.count(5)
print(f"Frequency of 5 is {ferquency}")

List = list(data)
Set = set(List)
print(List)
print(Set)



