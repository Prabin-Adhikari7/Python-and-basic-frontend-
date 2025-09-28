name=input("Enter your name: ") 
print("Hello " + name)
print(f"Hello {name}")
n=input("Enter your phone number: ")
print(f"Your phone number is {n}")
if n.isdigit() and len(n)==10:
    print("valid number")
elif n.isalpha() or len(n)>10 or len(n)<10:
    print("invalid number")
else:
    print("invalid input")

print(name[0])