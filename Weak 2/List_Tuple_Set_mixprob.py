"""
Advanced challenge
11. Do lists mein common elements find karo.
12. Set use karke do lists ke uncommon elements find karo.
13. Bina count() use kiye tuple mein element frequency find karo.

"""

A = [1, 3, 4, 7, 9]
B = [2, 3, 4, 8, 10]

Common_Element = list(set(A).intersection(set(B))) 
UnCommon_Element = list(set(A).symmetric_difference(set(B)))
print(f"Common Element : {Common_Element}")
print(f"Un common Element : {UnCommon_Element}")
