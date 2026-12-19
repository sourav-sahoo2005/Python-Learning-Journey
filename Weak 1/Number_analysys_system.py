# Build a Python program that accepts a number and performs multiple operations using loops.

# Requirements:
# 1. Accept a positive integer from the user.
# 2. Calculate the sum of its digits.
# 3. Count the number of digits.
# 4. Reverse the number.
# 5. Check whether it is a palindrome.
# 6. Check whether it is prime.
# 7. Calculate its factorial.
# 8. Display a formatted report.

# 1. Accept a positive integer from the user.
import sys
number = int(input("Enter a Number For perform some operation : "))
condition = True

while condition:
    print("""
    ==============MENU===============
    1. Calculate the sum of its digits.
    2. Count the number of digits.
    3. Reverse the number.
    4. Check whether it is a palindrome.
    5. Check whether it is prime.
    6. Calculate its factorial.
    """)
    
    choice = int(input("Enter Your Choice : "))

    if choice == 1 : 
        # Calculate the sum of its digits.
        sum = 0
        N = number
        while N > 0 :
            digit = N % 10
            sum = sum + digit
            N = N // 10
        print(sum)

    elif choice == 2 :
        # Count the number of digits.
        print(f"The {number} contain {len(str(number))} numbers of digits")

    elif choice == 3 :
        # Reverse the number.
        num = number
        rev_num = 0
        while num > 0 :
            digit = num % 10
            rev_num = rev_num * 10 + digit
            num //= 10
        print(f"Reverse of {number} is {rev_num}")

    elif choice == 4 :
        # Check whether it is a palindrome.
        if str(number) == str(number)[::-1] :
            print(f"The {number} is palindrome")
        else :
            print(f"The {number} is not Palindrome")

    elif choice == 5 :
        # Check whether it is prime.
        count = 0
        for i in range(1,(number // 2)+1):
            if number % i == 0:
                count = count + 1
        if count > 1 :
            print(f"The {number} is not prime")
        else :
            print(f"the {number} is prime")

    elif choice == 6 :
        # factorial Calculation.
        sys.set_int_max_str_digits(10000)
        fact = 1
        n = number
        while n > 0 :
            fact = fact * n
            n = n - 1

        print(f"Factorial of {number} is {fact}")
    else:
        condition = False
        print("Invalid Choice!, You are now going to exit from the main menu")









