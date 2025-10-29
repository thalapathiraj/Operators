a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
add=a+b
sub=a-b
mul=a*b
if b!=0:
    div=a/b
else:
    div="second number is zero"
print("Addition:",add)
print("Substraction:",sub)
print("Multiplication:",mul)
print("Division:",div)
