# List   se duplicate elements remove karo.

List   = [1,  1,  2,  2,  3,  6,  4,  7,  9,  2,  3,  6,  7,  9]
new_List   = []

for item in List   :
    if item in new_List   :
        continue
    else :
        new_List  .append(item)

List   = new_List  
new_List   = []
print(List  )
print(new_List  )


# another method
NewList = list(set(List)) # first the List converted to set (a set does not contain duplicate value) then it converted in to list .
print(NewList)


# Bina count() use kiye element ki frequency calculate karo.
for item in NewList :
    count = 0
    for j in List :
        if j == item :
            count = count + 1
    print(f"{item} : {count} ")
    





