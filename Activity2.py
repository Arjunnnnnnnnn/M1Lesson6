a=int(input("Enter an integer: "))
b=int(input("Enter an integer: "))
print(f"Is {a} not equal to {b}?", a!=b)

if a!=0:
    print(f"{a} is not equal to zero.")
else:
    print(f"{a} is zero.")

if a%b!=0:
    print(f"{a} is not divisible by {b}")
else:
    print(f"{a} is divisible by {b}")

c=input("Enter a string: ")
d=input("Enter a string: ")
if c!=d:
    print("Strings are not equal. ")
else:
    print("Given strings are equal.")