# Take your name as input and print it in uppercase and lowercase.

name  = str(input("Enter your name : "))
print(name.upper())
print(name.lower())

# Find the length of "Artificial Intelligence".

text = "Artificial Intelligence"
print(len(text))

# Count how many times "a" appears in "Banana".

frout = "Banana"
print(frout.count("a"))

# Remove extra spaces from "   Learn Python   ".

text =  "   Learn Python   "
print(text.strip(),"\n",text.lstrip(),"\n",text.rstrip())

# Take a sentence as input and count the number of words.

sentence = str(input("Enter a sentence : " ))
words = sentence.split(" ")
print(len(words))


# Replace "Java" with "Python" in a sentence.

sentence1 = "I love Java programming"
print(sentence1.replace("Java","Python"))


# Check whether a given string is a palindrome.

word = str(input("Enter a word to check the string is palindrome or not : "))
if word.lower() == word[::-1].lower() :
    print("Palindrome")
else:
    print("Not a Palindrome")
