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

print("\n")



# Print this Patteren 
#         *
#       * * *
#     * * * * *
#   * * * * * * *

# Logic
# If we number the rows from i = 1 to 4 (with rows = 4):
# Row (i)	Leading Spaces (rows - i)	Stars (2 * i - 1)	
# 1	        4 - 1 = 3 pairs	            2(1) - 1 = 1 star	      *
# 2	        4 - 2 = 2 pairs	            2(2) - 1 = 3 stars	    * * *
# 3	        4 - 3 = 1 pair	            2(3) - 1 = 5 stars	  * * * * *
# 4	        4 - 4 = 0 pairs	            2(4) - 1 = 7 stars	* * * * * * *

rows = 4
for i in range(1,rows + 1):
    for space in range(rows - i):
        print(" ",end=" ")

    for star in range(2 * i - 1):
        print("*",end=" ")

    print()







    