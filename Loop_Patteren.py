# for i in range(1, 6):
#     for j in range(i):
#         print("*", end=" ")
#     print()


# for i in range(1, 55):
#     print("* " * i)



# # sum of n natural numbers

# n = 10
# total = 0

# for i in range(1, n + 1):
#     total += i

#     print(i, end=" ")

# print("\n","Sum:", total)



# # Factorial of a number
# number = int(input("Enter a number for calculating factorial : "))
# fact = 1

# for i in range(1, number + 1):
#     fact = fact * i

# print(f"The factorial of {number} is : {fact}")


# # Multiplication Table 

# number = int(input("Enter a number print the multiplication table : "))

# for i in range(1 , 11) :
#     print(f"{number} X {i} = {number * i}")


# # Count the number of digit
# number = int(input("Enter a number : "))

# count = 0
# while number > 0 :
#     number //= 10
#     count += 1


# print(count)


# # Reverse a number using a loop.
# number = int(input("Enter a number : "))
# reversed_number = 0
# for i in range(len(str(number))) :
#     digit = number % 10
#     reversed_number =  ( reversed_number*10 ) + digit
#     number = number // 10

# print(reversed_number)


# # Check Prime
# number = int(input("Enter a number : "))

# counter = 0
# for i in range(1,(number//2)+1) :
#     if number % i == 0 :
#         counter += 1

# if counter > 1:
#     print("Not Prime")
# else:
#     print("Prime")


# Print the Fibonacci sequence up to N terms.
no_of_term = int(input("Enter number of term : "))

a = 0
b = 1
for i in range(no_of_term):
    print(a, end=" ")
    temp = a + b  
    a = b         
    b = temp 







