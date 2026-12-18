
# # Write a program to check whether a number is positive, negative, or zero.

# number = int(input("Enter a integer to check wheather it is a +ve or -ve : "))

# print(number)

# if str(number).startswith("-"):
#     print("The Number is Negative")
# elif number == 0:
#     print("The Number is Zero")
# else :
#     print("The Number is Positive")

# print("\n")

# # Check whether a person is eligible to vote.
# age = int(input("Enter your age : "))

# if age >= 18 : 
#     print("You are elegible to vote ")
# else : 
#     print("You are not eligible to vote ")

# print("\n")


# # Check whether a number is even or odd.

# number = int(input("Enter a number to check the number is even or odd : "))

# print("even") if number % 2 == 0 else print("Odd")  # ternary operation using if else statement

# # Create a simple login system with username and password.
# username = str(input("Enter your username : "))
# password = str(input("Enteryour password : "))

# if username == "Sourav" and password == "Sourav@2005" :
#     print("Login Successful....")
# else : 
#     print("Invalid Credentials !")


# Check whether a character is a vowel or consonant.
character = str(input("Enter a character to check wheather it is a vowel or consunant : "))
if len(character) == 1 and character.isalpha():
    if character.lower() in [ 'a','e','i','o','u'] : 
        print(f"{character} is a Vowel ")
    else:
        print(f"{character} is a consunant")
else:
    print("Invalid Input")
