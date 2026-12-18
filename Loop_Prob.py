# #  n term fibonassi series
# n = int(input("Enter a N : "))

# first = 0
# second = 1
# temp = 0

# for i in range(n):
#     if (i == 0 ) :
#         print(first,end=" ")
#     elif (i == 1):
#         print(second,end=" ")
#     else:
#         print(first + second, end=" ")
#         temp = first + second
#         first = second
#         second = temp




# Print this patteren
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()






    