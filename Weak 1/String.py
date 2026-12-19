name = "Sourav Sahoo"

# String Indexing in python
#    s   o   u   r   a   v   s   a   h   o   o
#    0   1   2   3   4   5   6   7   8   9  10
#   -11 -10 -9  -8  -7  -6  -5  -4  -3  -2  -1

print(type(name))
print(name[-5])

# String Slicing in Python
# String_name [ start : end : step ] step cannot be 0

domain = "messify-odi.vercel.app"

print(domain[0:10:2])
# print(domain[0:10:0]) this will show an error
print(domain[::2])  # starting from 0 to end with step 2 
print(name[::2])
print(name[::-1]) # reversing the string
print(name[-1::-1]) # reversing the string using -ve indexing

# Important Python String Methods

# A. Case conversion methods

print(name.upper())             # convert to Uppercase
print(name.lower())             # convert to Lowercase
print(name.capitalize())        # Capitalize first character
print(name.title())             # Capitalize Each Word
print(name.swapcase())          # Swap the uppercase to lowercase and lowercase to uppercase


# B. Removing spaces

text = "   Hello World   "

print(text.strip())     # remove the space from both end
print(text.lstrip())    # remove the space from left end  
print(text.rstrip())    # remove the space from right end


# C. Searching methods

print(domain.startswith("mess"))        # return boolean value
print(domain.endswith("app"))           # return boolean value
print(domain.find("odi"))               # find() returns -1 if the text is not found.
print(domain.count("vercel"))           #return number of occurrences of the substring in the given string
print(domain.index("app"))              # index() raises a ValueError if the text is not found.


# D. Replacing and splitting

new_domain = domain.replace("vercel","netlify")
print(new_domain)

# E. Splitting a string

words = domain.split(".")
print(words)

# F. Joining a list

list = ["Hello","Sourav","how","are","you"]
new_text = " ".join(list) 
print(new_text)

# G. Checking string content
print(name.isalnum())         # check if all characters are alphanumeric
print(name.isalpha())         # check if all characters are alphabetic
print(name.isdigit())         # check if all characters are digits
print(name.islower())         # check if all characters are lowercase
print(name.isupper())         # check if all characters are uppercase
print("   ".isspace())        # check if all characters are whitespaceP


# G. f-strings (very important) syntax - f"{}"
# f-strings allow variables to be inserted inside strings.
# same as temperal leteral in javascript syntax - `${}`

print(f"My name is {name} and I am learning Python.")

a = 10
b = 20

print(f"Sum = {a + b}")