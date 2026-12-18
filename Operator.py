#Arrithmatic Operator {+,-,*,/,//(floor division),%(Modulo),**(Exponential)}
print("Arrithmatic Operator")
a = 10
b = 3
print(
    a+b,"\n"
    , a-b,"\n"
    , a*b,"\n"
    , a/b,"\n"
    , a//b,"\n"
    , a%b,"\n"
    , a**b,"\n"

)

#Comparision Operator {==,!=,>,<,>=,<=}
print("Comparision Operator")
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b,"\n")

#Logical Operator
print("Logical Operator {and , or , not}")
age = 22
has_id = True

print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id,"\n")

#Assignment Operator {=,+=,-=,*=,/=,%=,**=,//=}
print("Assignment Operator")
x = 5
print(x)
x += 3
print(x)
x -= 2
print(x)
x *= 4
print(x)
x /= 2
print(x)
x %= 3
print(x)
x **= 2
print(x)
x //= 2
print(x, "\n")

#Membership Operator {in , not in}
print("Membership Operator")
list1 = [1, 2, 3, 4, 5]
print(3 in list1)
print(6 not in list1 , "\n")

#Identity Operator {is , is not}
print("Identity Operator")
a = 5
b = a
c = 10
print(b is a)
print(a is not c)
print(a == b)
print(a != c, "\n")


#Bitwise Operator {&, |, ^, ~, <<, >>}
print("Bitwise Operator")
x = 5
y = 3
print(x & y)
print(x | y)
print(x ^ y)
print(~x)
print(x << 1)
print(x >> 1)
